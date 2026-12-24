"""Unit tests for the error messages of `dsa run` (`dsa_cli/runner.py`)."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

from dsa_cli import runner

needs_cpp = pytest.mark.skipif(
    not (shutil.which("g++") or shutil.which("clang++")), reason="needs a C++ compiler"
)
needs_java = pytest.mark.skipif(
    not (shutil.which("javac") and shutil.which("java")), reason="needs a JDK"
)


def _write(path: Path, source: str) -> Path:
    path.write_text(source, encoding="utf-8")
    return path


def _hide_tools(monkeypatch: pytest.MonkeyPatch, *hidden: str) -> None:
    """Make `shutil.which` miss the given tools, and fail the test if anything is executed."""

    def fake_which(name: str) -> str | None:
        return None if name in hidden else f"/usr/bin/{name}"

    def fail_run(cmd: list[str], **_kwargs: object) -> None:
        pytest.fail(f"nothing should be executed, got {cmd}")

    monkeypatch.setattr(runner.shutil, "which", fake_which)
    monkeypatch.setattr(runner.subprocess, "run", fail_run)


@needs_cpp
def test_cpp_compile_error(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    src = _write(tmp_path / "A.cpp", "int main() { return missing_name; }\n")

    assert runner.run_solution(src) != 0

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("[COMPILE ERROR] A.cpp:\n")
    assert "missing_name" in captured.err  # the compiler's own message is kept
    assert "[RUNTIME ERROR]" not in captured.err


@needs_java
def test_java_compile_error(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    src = _write(
        tmp_path / "Main.java",
        "public class Main { public static void main(String[] a) { missingName(); } }\n",
    )

    assert runner.run_solution(src) != 0

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("[COMPILE ERROR] Main.java:\n")
    assert "missingName" in captured.err
    assert "[RUNTIME ERROR]" not in captured.err


@needs_cpp
def test_cpp_warnings_do_not_stop_the_run(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    src = _write(
        tmp_path / "A.cpp", '#include <cstdio>\nint main() { int unused; puts("done"); }\n'
    )

    assert runner.run_solution(src) == 0

    captured = capsys.readouterr()
    assert captured.out == "done\n"
    assert "[warnings]\n" in captured.err
    assert "[COMPILE ERROR]" not in captured.err
    assert "[OK] A.cpp finished in" in captured.err


@pytest.mark.parametrize(
    ("name", "source"),
    [
        pytest.param(
            "A.cpp",
            '#include <cstdio>\nint main() { puts("partial"); fputs("boom\\n", stderr); return 3; }\n',
            marks=needs_cpp,
            id="cpp",
        ),
        pytest.param(
            "Main.java",
            "public class Main { public static void main(String[] a) {"
            ' System.out.println("partial"); System.err.println("boom"); System.exit(3); } }\n',
            marks=needs_java,
            id="java",
        ),
        pytest.param(
            "A.py",
            'import sys\nprint("partial")\nprint("boom", file=sys.stderr)\nsys.exit(3)\n',
            id="py",
        ),
    ],
)
def test_non_zero_exit(
    name: str, source: str, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    src = _write(tmp_path / name, source)
    # A matching expected.txt must not turn a crash into a [PASS].
    _write(tmp_path / "expected.txt", "partial\n")

    assert runner.run_solution(src) == 3

    captured = capsys.readouterr()
    assert captured.out == "partial\n"  # output before the crash is still shown
    assert "boom" in captured.err
    assert f"[RUNTIME ERROR] {name} exited with code 3 (" in captured.err
    assert "[PASS]" not in captured.err


@needs_java
def test_java_uncaught_exception(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    src = _write(
        tmp_path / "Main.java",
        "public class Main { public static void main(String[] a) { int[] x = new int[1]; x[1] = 0; } }\n",
    )

    assert runner.run_solution(src) == 1

    err = capsys.readouterr().err
    assert "ArrayIndexOutOfBoundsException" in err
    assert "[RUNTIME ERROR] Main.java exited with code 1 (" in err


@pytest.mark.parametrize("ext", [".cpp", ".cc", ".cxx"])
def test_missing_cpp_compiler(
    ext: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    src = _write(tmp_path / f"A{ext}", "int main() {}\n")
    _hide_tools(monkeypatch, "g++", "clang++")

    assert runner.run_solution(src) == 1

    captured = capsys.readouterr()
    assert captured.out == ""
    assert (
        captured.err == "C++ compiler (g++/clang++) not found. Run `dsa doctor` for setup help.\n"
    )


def test_cpp_falls_back_to_clang(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    src = _write(tmp_path / "A.cpp", "int main() {}\n")
    _hide_tools(monkeypatch, "g++")
    commands: list[list[str]] = []

    def fake_run(cmd: list[str], **_kwargs: object) -> subprocess.CompletedProcess[str]:
        commands.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(runner.subprocess, "run", fake_run)

    assert runner.run_solution(src) == 0
    assert commands[0][0] == "/usr/bin/clang++"
    # The program that runs is the one clang++ was told to build.
    assert len(commands) == 2
    assert commands[1] == [commands[0][commands[0].index("-o") + 1]]


@pytest.mark.parametrize("missing", ["javac", "java"])
def test_missing_jdk(
    missing: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    src = _write(tmp_path / "Main.java", "public class Main {}\n")
    _hide_tools(monkeypatch, missing)

    assert runner.run_solution(src) == 1

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "JDK (javac/java) not found. Run `dsa doctor` for setup help.\n"
