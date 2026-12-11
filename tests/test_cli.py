"""End-to-end tests for both the Python CLI (`dsa_cli`) and Node.js CLI (`bin/dsa.mjs`)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from dsa_cli import runner
from dsa_cli.cli import main as cli_main
from dsa_cli.runner import PYPY_MISSING_HINT

ROOT = Path(__file__).resolve().parent.parent


def test_python_cli_list_search_get(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["list"]) == 0
    out = capsys.readouterr().out
    assert "sorted-list" in out and "fenwick" in out

    assert cli_main(["search", "xor"]) == 0
    out = capsys.readouterr().out
    assert "trie" in out

    out_file = tmp_path / "bit.py"
    assert cli_main(["get", "bit", "--lang", "py", "-o", str(out_file)]) == 0
    content = out_file.read_text(encoding="utf-8")
    assert "class RangeFenwick" in content
    assert 'if __name__ == "__main__":' not in content  # clean paste mode strips smoke test


def test_python_cli_snippets_install_and_uninstall(tmp_path: Path) -> None:
    # Seed a personal snippet file to ensure uninstall NEVER deletes user snippets
    personal = tmp_path / "my-personal.code-snippets"
    personal.write_text('{"Custom": {"prefix": "hi", "body": ["hi"]}}\n', encoding="utf-8")

    assert cli_main(["setup", "--dir", str(tmp_path), "--lang", "py", "--prefix-only"]) == 0
    installed = tmp_path / "dsa-cheatsheet-python.code-snippets"
    assert installed.exists()
    data = json.loads(installed.read_text(encoding="utf-8"))
    for spec in data.values():
        assert all(p.startswith("dsa-") for p in spec["prefix"])

    assert cli_main(["snippets", "uninstall", "--dir", str(tmp_path)]) == 0
    assert not installed.exists()
    assert personal.exists()


def test_python_cli_contest_scaffolding(tmp_path: Path) -> None:
    contest = tmp_path / "round-999"
    assert cli_main(["new", str(contest), "A", "B", "--lang", "py", "--stress"]) == 0
    assert (contest / "A.py").exists()
    assert (contest / "B.py").exists()
    assert (contest / "input.txt").exists()
    assert (contest / "stress_test.py").exists()

    contest_cpp = tmp_path / "round-cpp"
    assert cli_main(["new", str(contest_cpp), "A", "--lang", "cpp"]) == 0
    assert "CustomHash" in (contest_cpp / "A.cpp").read_text(encoding="utf-8")


def test_python_cli_bare_help_and_run_with_expected_diff(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Bare `dsa` with no args should print friendly help and exit 0 (not argparse error)
    assert cli_main([]) == 0
    assert "Quick start for beginners" in capsys.readouterr().out

    # Scaffold and run Python solution against auto-detected input.txt + expected.txt
    contest = tmp_path / "r1"
    assert cli_main(["new", str(contest), "A", "--lang", "py"]) == 0
    capsys.readouterr()
    (contest / "expected.txt").write_text("6\n", encoding="utf-8")
    assert cli_main(["run", str(contest / "A.py")]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "6"
    assert "[PASS]" in captured.err

    # Mismatched expected output returns non-zero with clear FAIL diff
    (contest / "expected.txt").write_text("999\n", encoding="utf-8")
    assert cli_main(["run", str(contest / "A.py")]) == 1
    assert "[FAIL]" in capsys.readouterr().err

    # C++20 compile & run via `dsa run`
    if shutil.which("g++"):
        contest_cpp = tmp_path / "rcpp"
        assert cli_main(["new", str(contest_cpp), "A", "--lang", "cpp"]) == 0
        (contest_cpp / "expected.txt").write_text("6\n", encoding="utf-8")
        assert cli_main(["run", str(contest_cpp / "A.cpp")]) == 0
        assert "[PASS]" in capsys.readouterr().err


def _no_pypy_which(real_which):
    return lambda name, *args, **kwargs: (
        None if name == "pypy3" else real_which(name, *args, **kwargs)
    )


def test_python_cli_run_pypy_missing_falls_back_to_cpython_with_hint(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(runner.shutil, "which", _no_pypy_which(shutil.which))
    sol = tmp_path / "A.py"
    sol.write_text("print(6)\n", encoding="utf-8")

    assert cli_main(["run", str(sol), "--pypy"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "6"  # still ran, with CPython
    assert PYPY_MISSING_HINT in captured.err
    assert "Install PyPy 3" in captured.err and "[OK]" in captured.err

    # the exit code is the program's own result
    sol.write_text("raise SystemExit(3)\n", encoding="utf-8")
    assert cli_main(["run", str(sol), "--pypy"]) == 3
    assert PYPY_MISSING_HINT in capsys.readouterr().err


def test_python_cli_run_pypy_uses_pypy3(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_pypy = str(tmp_path / "bin" / "pypy3")
    real_which = shutil.which
    monkeypatch.setattr(
        runner.shutil,
        "which",
        lambda name, *a, **kw: fake_pypy if name == "pypy3" else real_which(name, *a, **kw),
    )
    calls: list[list[str]] = []

    def fake_run(cmd, **kwargs):
        calls.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, stdout="6\n", stderr="")

    monkeypatch.setattr(runner.subprocess, "run", fake_run)
    sol = tmp_path / "A.py"
    sol.write_text("print(6)\n", encoding="utf-8")

    assert cli_main(["run", str(sol), "--pypy"]) == 0
    assert calls == [[fake_pypy, str(sol)]]
    err = capsys.readouterr().err
    assert "[OK]" in err and PYPY_MISSING_HINT not in err

    # --pypy only affects .py files; without it CPython runs as before
    calls.clear()
    assert cli_main(["run", str(sol)]) == 0
    assert calls == [[sys.executable, str(sol)]]


def _isolated_path(bin_dir: Path, fake_pypy: bool) -> str:
    """A PATH holding only symlinks to what the Node `dsa run` needs (and optionally a fake pypy3)."""
    bin_dir.mkdir()
    for name in ("node", "which", "python3"):
        real = shutil.which(name)
        assert real, f"{name} not found"
        (bin_dir / name).symlink_to(real)
    if fake_pypy:
        script = bin_dir / "pypy3"
        script.write_text(
            f'#!/bin/sh\necho "fake-pypy3" >&2\nexec "{sys.executable}" "$@"\n', encoding="utf-8"
        )
        script.chmod(0o755)
    return str(bin_dir)


def _node_run_pypy(tmp_path: Path, fake_pypy: bool) -> subprocess.CompletedProcess[str]:
    sol = tmp_path / "A.py"
    sol.write_text("print(6)\n", encoding="utf-8")
    env = {**os.environ, "PATH": _isolated_path(tmp_path / "bin", fake_pypy)}
    return subprocess.run(
        [str(tmp_path / "bin" / "node"), str(ROOT / "bin" / "dsa.mjs"), "run", str(sol), "--pypy"],
        capture_output=True,
        text=True,
        env=env,
    )


posix_node = pytest.mark.skipif(
    sys.platform == "win32" or shutil.which("node") is None or shutil.which("which") is None,
    reason="needs Node.js, the POSIX `which` command, symlinks and a POSIX shell",
)


@posix_node
def test_node_cli_run_pypy_missing_falls_back_like_python(tmp_path: Path) -> None:
    r = _node_run_pypy(tmp_path, fake_pypy=False)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "6"
    assert PYPY_MISSING_HINT in r.stderr  # identical hint text in both CLIs
    assert "[OK]" in r.stderr


@posix_node
def test_node_cli_run_pypy_uses_pypy3(tmp_path: Path) -> None:
    r = _node_run_pypy(tmp_path, fake_pypy=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "6"
    assert "fake-pypy3" in r.stderr and "[OK]" in r.stderr
    assert PYPY_MISSING_HINT not in r.stderr


def test_package_readme_pypi_npm_safe() -> None:
    txt = (ROOT / "PACKAGE_README.md").read_text(encoding="utf-8")
    assert "](./" not in txt and "](../" not in txt, "PACKAGE_README.md must use absolute URLs for PyPI/npm"
    assert "$O(" not in txt, "PACKAGE_README.md must avoid raw LaTeX for PyPI/npm rendering"


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_node_cli_parity(tmp_path: Path) -> None:
    bin_path = str(ROOT / "bin" / "dsa.mjs")

    r_list = subprocess.run(["node", bin_path, "list"], capture_output=True, text=True, check=True)
    assert "sorted-list" in r_list.stdout and "fenwick" in r_list.stdout

    out_cpp = tmp_path / "lca.cpp"
    subprocess.run(
        ["node", bin_path, "get", "lca", "--lang", "cpp", "-o", str(out_cpp)],
        capture_output=True,
        text=True,
        check=True,
    )
    cpp_txt = out_cpp.read_text(encoding="utf-8")
    assert "class BinaryLiftingLCA" in cpp_txt
    assert "int main()" not in cpp_txt

    snip_dir = tmp_path / "snips"
    subprocess.run(
        ["node", bin_path, "setup", "--dir", str(snip_dir), "--lang", "py"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert (snip_dir / "dsa-cheatsheet-python.code-snippets").exists()

    contest_dir = tmp_path / "cf-node"
    subprocess.run(
        ["node", bin_path, "new", str(contest_dir), "A", "B", "--lang", "py"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert (contest_dir / "A.py").exists() and (contest_dir / "input.txt").exists()

    (contest_dir / "expected.txt").write_text("6\n", encoding="utf-8")
    r_run = subprocess.run(
        ["node", bin_path, "run", str(contest_dir / "A.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert r_run.stdout.strip() == "6" and "[PASS]" in r_run.stderr

    r_stress = subprocess.run(
        [
            "node",
            bin_path,
            "stress",
            "--gen",
            f"{sys.executable} -c 'print(5)'",
            "--sol",
            f"{sys.executable} -c 'print(int(input())*2)'",
            "--brute",
            f"{sys.executable} -c 'print(int(input())+5)'",
            "--runs",
            "3",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "All 3 randomized cases passed" in r_stress.stdout
