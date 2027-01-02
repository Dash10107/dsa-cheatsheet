"""End-to-end tests for both the Python CLI (`dsa_cli`) and Node.js CLI (`bin/dsa.mjs`)."""

from __future__ import annotations

import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from dsa_cli import cli as cli_mod
from dsa_cli import listen as listen_mod
from dsa_cli import runner
from dsa_cli.cli import _generate_completion, _parse_problems_from_markdown, copy_to_clipboard
from dsa_cli.cli import main as cli_main
from dsa_cli.listen import create_listener_server, scaffold_problem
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



@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_node_cli_init(tmp_path: Path) -> None:
    bin_path = str(ROOT / "bin" / "dsa.mjs")

    init_ws = tmp_path / "node-init-ws"
    init_ws.mkdir()
    init_snips = tmp_path / "node-init-snips"
    r_init = subprocess.run(
        ["node", bin_path, "init", "--non-interactive", "--dir", str(init_snips)],
        cwd=init_ws,
        capture_output=True,
        text=True,
        timeout=15,
        check=True,
    )
    assert (init_snips / "dsa-cheatsheet-python.code-snippets").exists()
    assert (init_ws / "practice-1" / "A.py").exists()
    assert (init_ws / "practice-1" / "expected.txt").exists()
    assert "[PASS]" in r_init.stderr

    ws2 = tmp_path / "node-init-piped"
    ws2.mkdir()
    r_piped = subprocess.run(
        ["node", bin_path, "init", "--dir", str(init_snips)],
        cwd=ws2,
        input="py\nn\ny\n",
        capture_output=True,
        text=True,
        timeout=15,
        check=True,
    )
    assert (ws2 / "practice-1" / "A.py").exists()
    assert "[PASS]" in r_piped.stderr


def test_python_cli_init_non_interactive_and_piped_stdin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    ws1 = tmp_path / "ws1"
    ws1.mkdir()
    snip_dir1 = tmp_path / "snips1"
    monkeypatch.chdir(ws1)

    assert cli_main(["init", "--non-interactive", "--dir", str(snip_dir1)]) == 0
    captured = capsys.readouterr()
    assert (snip_dir1 / "dsa-cheatsheet-python.code-snippets").exists()
    assert (ws1 / "practice-1" / "A.py").exists()
    assert (ws1 / "practice-1" / "input.txt").exists()
    assert (ws1 / "practice-1" / "expected.txt").exists()
    assert "6" in captured.out
    assert "[PASS]" in captured.err

    ws2 = tmp_path / "ws2"
    ws2.mkdir()
    snip_dir2 = tmp_path / "snips2"
    monkeypatch.chdir(ws2)
    monkeypatch.setattr("sys.stdin", io.StringIO("py\nn\ny\n"))

    assert cli_main(["init", "--dir", str(snip_dir2)]) == 0
    captured2 = capsys.readouterr()
    assert "Preferred language" in captured2.out
    assert not (snip_dir2 / "dsa-cheatsheet-python.code-snippets").exists()
    assert (ws2 / "practice-1" / "A.py").exists()
    assert "[PASS]" in captured2.err

def test_cli_init_invalid_lang_and_piped_retry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    ws = tmp_path / "ws-invalid"
    ws.mkdir()
    monkeypatch.chdir(ws)

    assert cli_main(["init", "--non-interactive", "--lang", "rust"]) == 1
    err1 = capsys.readouterr().err
    assert "Unsupported language" in err1

    assert cli_main(["init", "--lang", "rust"]) == 1
    err2 = capsys.readouterr().err
    assert "Unsupported language" in err2

    # Supported alias works and piped invalid answer retries cleanly
    monkeypatch.setattr("sys.stdin", io.StringIO("rust\njava\nn\ny\n"))
    assert cli_main(["init", "--lang", "python"]) == 0
    out3 = capsys.readouterr().out
    assert "Please try again." in out3
    assert (ws / "practice-1" / "A.java").exists()
    assert not (ws / "practice-1" / "A.py").exists()

    if shutil.which("node") is not None:
        bin_path = str(ROOT / "bin" / "dsa.mjs")
        r_bad = subprocess.run(
            ["node", bin_path, "init", "--non-interactive", "--lang", "rust"],
            cwd=ws,
            capture_output=True,
            text=True,
            timeout=15,
        )
        assert r_bad.returncode == 1
        assert "Unsupported language" in r_bad.stderr

        ws_node = tmp_path / "ws-node-retry"
        ws_node.mkdir()
        r_retry = subprocess.run(
            ["node", bin_path, "init"],
            cwd=ws_node,
            input="rust\njava\nn\ny\n",
            capture_output=True,
            text=True,
            timeout=15,
            check=True,
        )
        assert "Please try again." in r_retry.stdout
        assert (ws_node / "practice-1" / "A.java").exists()
        assert not (ws_node / "practice-1" / "A.py").exists()


def _post_json(url: str, payload: dict | str) -> tuple[int, dict]:
    raw = (payload if isinstance(payload, str) else json.dumps(payload)).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        return err.code, json.loads(err.read().decode("utf-8"))


def test_python_cli_listen_scaffolds_problem_and_tests(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    payload = {
        "name": "A. Two Sum!",
        "group": "Codeforces - Round 999",
        "tests": [
            {"input": "1\n3\n1 2 3\n", "output": "6\n"},
            {"input": "2\n1\n5\n", "output": "5\n"},
        ],
    }

    py_dir = tmp_path / "py"
    server = create_listener_server(port=0, base_dir=py_dir, lang="py")
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/"
        status, body = _post_json(url, payload)
        assert status == 200
        assert body == {"status": "ok"}

        bad_status, _ = _post_json(url, "{not-json")
        assert bad_status == 400
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)

    prob_dir = py_dir / "a-two-sum"
    assert (prob_dir / "solution.py").exists()
    assert "def solve()" in (prob_dir / "solution.py").read_text(encoding="utf-8")
    assert (prob_dir / "input1.txt").read_text(encoding="utf-8") == "1\n3\n1 2 3\n"
    assert (prob_dir / "expected1.txt").read_text(encoding="utf-8") == "6\n"
    assert (prob_dir / "input2.txt").read_text(encoding="utf-8") == "2\n1\n5\n"
    assert (prob_dir / "expected2.txt").read_text(encoding="utf-8") == "5\n"

    # C++ and Java starter scaffolding via listener
    for lang, fname, needle in (
        ("cpp", "solution.cpp", "CustomHash"),
        ("java", "Main.java", "public class Main"),
    ):
        lang_dir = tmp_path / lang
        srv = create_listener_server(port=0, base_dir=lang_dir, lang=lang)
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            st, _ = _post_json(f"http://127.0.0.1:{srv.server_port}/", payload)
            assert st == 200
        finally:
            srv.shutdown()
            srv.server_close()
            t.join(timeout=2)
        assert needle in (lang_dir / "a-two-sum" / fname).read_text(encoding="utf-8")

    # Invalid language fails cleanly via CLI
    assert cli_main(["listen", "--lang", "rust"]) == 1
    assert "Unsupported language" in capsys.readouterr().err


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_node_cli_listen_parity(tmp_path: Path) -> None:
    bin_path = str(ROOT / "bin" / "dsa.mjs")
    out_dir = tmp_path / "node-listen"
    proc = subprocess.Popen(
        ["node", bin_path, "listen", "--lang", "cpp", "--port", "0", "--dir", str(out_dir)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        assert proc.stdout is not None
        banner = proc.stdout.readline()
        match = re.search(r"http://127\.0\.0\.1:(\d+)", banner)
        assert match is not None, f"Unexpected listen banner: {banner!r}"
        port = int(match.group(1))

        payload = {
            "name": "A. Two Sum!",
            "group": "Codeforces - Round 999",
            "tests": [
                {"input": "1\n3\n1 2 3\n", "output": "6\n"},
                {"input": "2\n1\n5\n", "output": "5\n"},
            ],
        }
        status, body = _post_json(f"http://127.0.0.1:{port}/", payload)
        assert status == 200
        assert body == {"status": "ok"}
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)

    prob_dir = out_dir / "a-two-sum"
    assert (prob_dir / "solution.cpp").exists()
    assert "CustomHash" in (prob_dir / "solution.cpp").read_text(encoding="utf-8")
    assert (prob_dir / "input1.txt").read_text(encoding="utf-8") == "1\n3\n1 2 3\n"
    assert (prob_dir / "expected1.txt").read_text(encoding="utf-8") == "6\n"
    assert (prob_dir / "input2.txt").read_text(encoding="utf-8") == "2\n1\n5\n"
    assert (prob_dir / "expected2.txt").read_text(encoding="utf-8") == "5\n"


def test_python_cli_listen_path_traversal_protection(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    resolved_out = out_dir.resolve()

    for raw_name in ("../../etc/passwd", "..", "../..", "/abs/path"):
        prob_dir, _ = scaffold_problem(
            {"name": raw_name, "tests": [{"input": "1\n", "output": "1\n"}]},
            base_dir=out_dir,
            lang="py",
        )
        assert prob_dir.is_relative_to(resolved_out)
        assert prob_dir != resolved_out
        assert (prob_dir / "solution.py").exists()
        assert (prob_dir / "input1.txt").exists()

    # Even if slug sanitization is bypassed, the containment check rejects traversal
    monkeypatch.setattr(listen_mod, "sanitize_problem_name", lambda _name: "../escape")
    with pytest.raises(ValueError, match="Invalid problem directory path"):
        scaffold_problem({"name": "evil", "tests": []}, base_dir=out_dir, lang="py")


def test_python_cli_doctor_reports_python_and_editor_status(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # Nothing on PATH: every tool is reported as not found, doctor still exits 0
    monkeypatch.setattr(shutil, "which", lambda name, *args, **kwargs: None)
    assert cli_main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert "environment check" in out
    assert "python3" in out and "Python 3" in out
    assert "not found" in out
    assert "Detected editors & installed snippet packs:" in out

    # python3 present: its row flips to OK with the resolved path
    monkeypatch.setattr(
        shutil,
        "which",
        lambda name, *args, **kwargs: sys.executable if name == "python3" else None,
    )
    assert cli_main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert f"OK ({sys.executable})" in out
    assert "Detected editors & installed snippet packs:" in out


def test_python_cli_stress_reports_counterexample_on_mismatch(
    tmp_path: Path, capfd: pytest.CaptureFixture[str]
) -> None:
    # --sol deliberately disagrees with --brute: stress must fail and show the case.
    # cmd_stress runs the bundled script as a subprocess, so capture at fd level.
    save_file = tmp_path / "failing_case.txt"
    rc = cli_main(
        [
            "stress",
            "--gen",
            shlex.join([sys.executable, "-c", "print(5)"]),
            "--sol",
            shlex.join([sys.executable, "-c", "print(int(input()) * 2)"]),
            "--brute",
            shlex.join([sys.executable, "-c", "print(int(input()) + 1)"]),
            "--runs",
            "3",
            "--save",
            str(save_file),
        ]
    )
    out = capfd.readouterr().out.replace("\r\n", "\n")
    assert rc == 1
    assert "Mismatch on case #1" in out
    assert "--- input ---\n5\n" in out
    assert "--- expected ---\n6\n" in out
    assert "--- actual ---\n10\n" in out
    assert save_file.read_text(encoding="utf-8").strip() == "5"

    # When --sol and --brute agree, every case passes and the exit code is 0
    rc = cli_main(
        [
            "stress",
            "--gen",
            shlex.join([sys.executable, "-c", "print(5)"]),
            "--sol",
            shlex.join([sys.executable, "-c", "print(int(input()) * 2)"]),
            "--brute",
            shlex.join([sys.executable, "-c", "print(int(input()) + 5)"]),
            "--runs",
            "3",
            "--save",
            str(save_file),
        ]
    )
    assert rc == 0
    assert "All 3 randomized cases passed." in capfd.readouterr().out


def test_python_cli_get_full_preserves_smoke_main(tmp_path: Path) -> None:
    # Default `dsa get` strips the smoke-test main block for clean pasting
    clean_file = tmp_path / "bit_clean.py"
    assert cli_main(["get", "bit", "--lang", "py", "-o", str(clean_file)]) == 0
    clean = clean_file.read_text(encoding="utf-8")
    assert "class RangeFenwick" in clean
    assert 'if __name__ == "__main__":' not in clean

    # --full keeps the whole template, smoke-test main block included
    full_file = tmp_path / "bit_full.py"
    assert cli_main(["get", "bit", "--lang", "py", "--full", "-o", str(full_file)]) == 0
    full = full_file.read_text(encoding="utf-8")
    assert 'if __name__ == "__main__":' in full


def test_python_cli_search_no_match(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["search", "qqqzzz-no-such-template"]) == 0
    assert "No matching templates found" in capsys.readouterr().out


_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def _normalize_cli_output(text: str) -> str:
    cleaned = _ANSI_RE.sub("", text).replace("\r\n", "\n")
    return "\n".join(line.rstrip() for line in cleaned.strip().splitlines())


def _run_python_cli(*args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONUTF8": "1"}
    return subprocess.run(
        [sys.executable, "-m", "dsa_cli", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )


def _run_node_cli(*args: str) -> subprocess.CompletedProcess[str]:
    node = shutil.which("node")
    assert node is not None, "Node.js not installed"
    env = {**os.environ, "PYTHONUTF8": "1"}
    return subprocess.run(
        [node, str(ROOT / "bin" / "dsa.mjs"), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_version() -> None:
    py_res = _run_python_cli("--version")
    node_res = _run_node_cli("--version")

    assert py_res.returncode == node_res.returncode == 0
    py_out = _normalize_cli_output(py_res.stdout)
    node_out = _normalize_cli_output(node_res.stdout)
    assert py_out == node_out
    assert py_out.startswith("dsa-templates ")


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_list_data_structure() -> None:
    py_res = _run_python_cli("list", "data-structure")
    node_res = _run_node_cli("list", "data-structure")

    assert py_res.returncode == node_res.returncode == 0
    # Python CLI appends a `Total: N templates...` footer line; Node CLI prints only the table.
    py_table = "\n".join(
        line
        for line in _normalize_cli_output(py_res.stdout).splitlines()
        if not line.startswith("Total: ")
    ).strip()
    node_table = _normalize_cli_output(node_res.stdout)

    assert py_table == node_table
    for slug in ("sorted-list", "dsu", "fenwick", "segtree"):
        assert slug in py_table


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_search_segment() -> None:
    py_res = _run_python_cli("search", "segment")
    node_res = _run_node_cli("search", "segment")

    assert py_res.returncode == node_res.returncode == 0
    py_out = _normalize_cli_output(py_res.stdout)
    node_out = _normalize_cli_output(node_res.stdout)
    assert py_out == node_out
    assert "segtree" in py_out
    assert "geometry" in py_out


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_search_codeforces_keeps_sorted_list() -> None:
    py_res = _run_python_cli("search", "codeforces", "--json")
    node_res = _run_node_cli("search", "codeforces", "--json")
    assert py_res.returncode == node_res.returncode == 0
    rows = json.loads(py_res.stdout)
    assert rows == json.loads(node_res.stdout)
    sorted_list = next((row for row in rows if row["id"] == "sorted-list"), None)
    assert sorted_list is not None, "Codeforces search must retain SortedList"
    assert sorted_list["languages"] == ["cpp", "java", "py"]


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_get_fenwick_py() -> None:
    py_res = _run_python_cli("get", "fenwick", "--lang", "py")
    node_res = _run_node_cli("get", "fenwick", "--lang", "py")

    assert py_res.returncode == node_res.returncode == 0
    py_out = _normalize_cli_output(py_res.stdout)
    node_out = _normalize_cli_output(node_res.stdout)
    assert py_out == node_out
    assert "class FenwickTree" in py_out
    assert "class RangeFenwick" in py_out
    assert 'if __name__ == "__main__":' not in py_out


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_unknown_template() -> None:
    py_res = _run_python_cli("get", "nonexistent-template-xyz")
    node_res = _run_node_cli("get", "nonexistent-template-xyz")

    assert py_res.returncode == node_res.returncode == 1
    assert _normalize_cli_output(py_res.stdout) == ""
    assert _normalize_cli_output(node_res.stdout) == ""
    assert "Template 'nonexistent-template-xyz' not found." in _normalize_cli_output(py_res.stderr)
    assert "Template 'nonexistent-template-xyz' not found." in _normalize_cli_output(node_res.stderr)


_EXPECTED_JSON_KEYS = {"id", "name", "category", "prefix", "languages"}


def test_python_cli_list_and_search_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["list", "--json"]) == 0
    all_entries = json.loads(capsys.readouterr().out)
    assert isinstance(all_entries, list) and len(all_entries) >= 1
    for entry in all_entries:
        assert set(entry.keys()) == _EXPECTED_JSON_KEYS
        assert isinstance(entry["languages"], list)
        assert entry["languages"] == sorted(entry["languages"])

    assert cli_main(["list", "data-structure", "--json"]) == 0
    ds_entries = json.loads(capsys.readouterr().out)
    assert ds_entries and all(e["category"] == "data-structure" for e in ds_entries)

    assert cli_main(["search", "segtree", "--json"]) == 0
    seg_after = json.loads(capsys.readouterr().out)
    assert cli_main(["search", "--json", "segtree"]) == 0
    seg_before = json.loads(capsys.readouterr().out)
    assert seg_after == seg_before
    assert any(e["id"] == "segtree" for e in seg_after)
    for entry in seg_after:
        assert set(entry.keys()) == _EXPECTED_JSON_KEYS

    assert cli_main(["search", "qqqzzz-no-such-template", "--json"]) == 0
    empty_out = capsys.readouterr().out
    assert json.loads(empty_out) == []


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_list_and_search_json() -> None:
    for argv in (
        ["list", "--json"],
        ["list", "data-structure", "--json"],
        ["list", "--json", "data-structure"],
        ["search", "segtree", "--json"],
        ["search", "--json", "segtree"],
        ["search", "qqqzzz-no-such-template", "--json"],
    ):
        py_res = _run_python_cli(*argv)
        node_res = _run_node_cli(*argv)
        assert py_res.returncode == node_res.returncode == 0
        py_data = json.loads(py_res.stdout)
        node_data = json.loads(node_res.stdout)
        assert py_data == node_data
        for entry in node_data:
            assert set(entry.keys()) == _EXPECTED_JSON_KEYS
            assert entry["languages"] == sorted(entry["languages"])


def test_python_cli_info(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["info", "fenwick"]) == 0
    out = capsys.readouterr().out
    assert "ID:         fenwick" in out
    assert "Name:" in out
    assert "Category:   data-structure" in out
    assert "Languages:  cpp, py" in out
    assert "Prefix:     dsa-bit (short: bit)" in out
    assert "README:     https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/fenwick-tree/README.md" in out
    assert "class FenwickTree" not in out
    assert "class RangeFenwick" not in out

    assert cli_main(["info", "tree"]) == 1
    err = capsys.readouterr().err
    assert "Template 'tree' not found." in err
    assert "Did you mean:" in err

    assert cli_main(["info", "nonexistent-template-xyz"]) == 1
    err_none = capsys.readouterr().err
    assert "Template 'nonexistent-template-xyz' not found." in err_none


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_info() -> None:
    py_res = _run_python_cli("info", "fenwick")
    node_res = _run_node_cli("info", "fenwick")
    assert py_res.returncode == node_res.returncode == 0
    py_out = _normalize_cli_output(py_res.stdout)
    node_out = _normalize_cli_output(node_res.stdout)
    assert py_out == node_out
    assert "Category:   data-structure" in py_out
    assert "Languages:  cpp, py" in py_out
    assert "Prefix:     dsa-bit (short: bit)" in py_out
    assert "data-structures/fenwick-tree/README.md" in py_out
    assert "class FenwickTree" not in py_out

    py_typo = _run_python_cli("info", "tree")
    node_typo = _run_node_cli("info", "tree")
    assert py_typo.returncode == node_typo.returncode == 1
    assert _normalize_cli_output(py_typo.stdout) == ""
    assert _normalize_cli_output(node_typo.stdout) == ""
    py_err = _normalize_cli_output(py_typo.stderr)
    node_err = _normalize_cli_output(node_typo.stderr)
    assert py_err == node_err
    assert "Template 'tree' not found." in py_err
    assert "Did you mean:" in py_err

    py_miss = _run_python_cli("info", "nonexistent-template-xyz")
    node_miss = _run_node_cli("info", "nonexistent-template-xyz")
    assert py_miss.returncode == node_miss.returncode == 1
    assert _normalize_cli_output(py_miss.stderr) == _normalize_cli_output(node_miss.stderr)


@pytest.mark.parametrize(("name", "ext"), [("bit", "py"), ("seg", "cpp"), ("graphs", "java")])
def test_diff_clean_get_output(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], name: str, ext: str
) -> None:
    file = tmp_path / f"my solution.{ext}"
    assert cli_main(["get", name, "--lang", ext]) == 0
    source = capsys.readouterr().out
    file.write_bytes(source.replace("\n", "\r\n").encode())
    assert cli_main(["diff", name, str(file)]) == 0
    assert capsys.readouterr().out == ""
    if shutil.which("node"):
        result = _run_node_cli("diff", name, str(file))
        assert result.returncode == 0, result.stderr
        assert result.stdout == ""


def test_diff_shows_separate_changes_without_running_or_editing(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    file = tmp_path / "solution.cpp"
    assert cli_main(["get", "bit"]) == 0
    lines = capsys.readouterr().out.splitlines()
    original = lines[0]
    lines[0] = "raise RuntimeError('do not execute')"
    lines.append("# local addition")
    source = "\n".join(lines).encode()
    file.write_bytes(source)
    args = ["diff", "bit", str(file), "--lang", "py"]
    assert cli_main(args) == 1
    diff = capsys.readouterr().out
    assert diff.startswith(f"--- data-structures/fenwick-tree/template.py\n+++ {file}\n")
    assert diff.count("\n@@ ") == 2
    assert f"-{original}\n+{lines[0]}\n" in diff
    assert diff.endswith("+# local addition\n")
    if shutil.which("node"):
        result = _run_node_cli(*args)
        assert result.returncode == 1, result.stderr
        assert result.stdout == diff
    assert file.read_bytes() == source


@pytest.mark.parametrize("option", ["-l", "--lang"])
def test_diff_rejects_missing_language_value(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], option: str
) -> None:
    assert cli_main(["get", "bit"]) == 0
    file = tmp_path / "solution.py"
    file.write_text(capsys.readouterr().out, encoding="utf-8")
    args = ["diff", "bit", str(file), option]
    python = _run_python_cli(*args)
    assert python.returncode == 2 and python.stderr and not python.stdout
    if shutil.which("node"):
        node = _run_node_cli(*args)
        assert node.returncode == 2 and node.stderr and not node.stdout


def test_diff_empty_local_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    file = tmp_path / "empty.py"
    file.write_bytes(b"")
    assert cli_main(["get", "bit"]) == 0
    lines = capsys.readouterr().out.splitlines()
    args = ["diff", "bit", str(file)]
    assert cli_main(args) == 1
    diff = capsys.readouterr().out
    assert diff.splitlines()[2:] == [f"@@ -1,{len(lines)} +0,0 @@", *("-" + line for line in lines)]
    if shutil.which("node"):
        result = _run_node_cli(*args)
        assert result.returncode == 1
        assert result.stdout == diff


@pytest.mark.parametrize("suffix", [".txt", ".py", ".java"])
def test_diff_reports_input_errors(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], suffix: str
) -> None:
    # Unknown extension, missing file, and unavailable language respectively.
    file = tmp_path / ("solution" + suffix)
    if suffix != ".py":
        file.write_bytes(b"")
    args = ["diff", "bit", str(file)]
    assert cli_main(args) == 2
    captured = capsys.readouterr()
    assert not captured.out
    assert captured.err and "Traceback" not in captured.err
    if shutil.which("node"):
        result = _run_node_cli(*args)
        assert result.returncode == 2
        assert result.stderr and not result.stdout


def test_python_cli_new_expected_flag(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    default_dir = tmp_path / "default"
    assert cli_main(["new", str(default_dir), "A", "--lang", "py"]) == 0
    assert (default_dir / "input.txt").read_text(encoding="utf-8") == "1\n3\n1 2 3\n"
    assert not (default_dir / "expected.txt").exists()

    long_dir = tmp_path / "long"
    assert cli_main(["new", str(long_dir), "A", "--lang", "py", "--expected"]) == 0
    assert (long_dir / "input.txt").read_text(encoding="utf-8") == "1\n3\n1 2 3\n"
    assert (long_dir / "expected.txt").read_text(encoding="utf-8") == "6\n"

    short_dir = tmp_path / "short"
    assert cli_main(["new", str(short_dir), "-e", "A", "B", "--lang", "py"]) == 0
    assert (short_dir / "A.py").exists() and (short_dir / "B.py").exists()
    assert (short_dir / "expected.txt").read_text(encoding="utf-8") == "6\n"
    capsys.readouterr()

    # Overwrite behavior: do not clobber existing expected.txt without --force
    (long_dir / "expected.txt").write_text("custom\n", encoding="utf-8")
    assert cli_main(["new", str(long_dir), "A", "--lang", "py", "--expected"]) == 0
    assert (long_dir / "expected.txt").read_text(encoding="utf-8") == "custom\n"
    assert "No new files created" in capsys.readouterr().out

    assert cli_main(["new", str(long_dir), "A", "--lang", "py", "--expected", "--force"]) == 0
    assert (long_dir / "expected.txt").read_text(encoding="utf-8") == "6\n"


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_new_expected(tmp_path: Path) -> None:
    def _run_pair(sub_args: list[str], py_rel: str, node_rel: str):
        py_res = subprocess.run(
            [sys.executable, "-m", "dsa_cli", "new", py_rel, *sub_args],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONUTF8": "1", "PYTHONPATH": str(ROOT)},
        )
        node_res = subprocess.run(
            [shutil.which("node"), str(ROOT / "bin" / "dsa.mjs"), "new", node_rel, *sub_args],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env={**os.environ, "PYTHONUTF8": "1"},
        )
        assert py_res.returncode == node_res.returncode == 0
        py_out = _normalize_cli_output(py_res.stdout).replace(py_rel, "<DIR>").replace("\\", "/")
        node_out = _normalize_cli_output(node_res.stdout).replace(node_rel, "<DIR>").replace("\\", "/")
        assert py_out == node_out

    # Without --expected: neither CLI creates expected.txt
    _run_pair(["A", "--lang", "py"], "py-default", "node-default")
    assert not (tmp_path / "py-default" / "expected.txt").exists()
    assert not (tmp_path / "node-default" / "expected.txt").exists()

    # With --expected
    _run_pair(["A", "--lang", "py", "--expected"], "py-long", "node-long")
    py_exp = (tmp_path / "py-long" / "expected.txt").read_text(encoding="utf-8")
    node_exp = (tmp_path / "node-long" / "expected.txt").read_text(encoding="utf-8")
    assert py_exp == node_exp == "6\n"

    # With -e placed before problem names (must not swallow "A")
    _run_pair(["-e", "A", "B", "--lang", "py"], "py-short", "node-short")
    assert (tmp_path / "py-short" / "A.py").exists() and (tmp_path / "node-short" / "A.py").exists()
    assert (tmp_path / "py-short" / "B.py").exists() and (tmp_path / "node-short" / "B.py").exists()
    assert (tmp_path / "py-short" / "expected.txt").read_text(encoding="utf-8") == "6\n"
    assert (tmp_path / "node-short" / "expected.txt").read_text(encoding="utf-8") == "6\n"

    # Preserve existing expected.txt without --force, overwrite with --force
    (tmp_path / "py-long" / "expected.txt").write_text("custom\n", encoding="utf-8")
    (tmp_path / "node-long" / "expected.txt").write_text("custom\n", encoding="utf-8")
    _run_pair(["A", "--lang", "py", "--expected"], "py-long", "node-long")
    assert (tmp_path / "py-long" / "expected.txt").read_text(encoding="utf-8") == "custom\n"
    assert (tmp_path / "node-long" / "expected.txt").read_text(encoding="utf-8") == "custom\n"

    _run_pair(["A", "--lang", "py", "--expected", "--force"], "py-long", "node-long")
    assert (tmp_path / "py-long" / "expected.txt").read_text(encoding="utf-8") == "6\n"
    assert (tmp_path / "node-long" / "expected.txt").read_text(encoding="utf-8") == "6\n"

    # Regression check: `dsa run --expected <file>` still treats --expected as a value option in Node
    custom_exp = tmp_path / "custom-expected.txt"
    custom_exp.write_text("6\n", encoding="utf-8")
    r_run = subprocess.run(
        [
            shutil.which("node"),
            str(ROOT / "bin" / "dsa.mjs"),
            "run",
            str(tmp_path / "node-default" / "A.py"),
            "--expected",
            str(custom_exp),
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert r_run.returncode == 0
    assert "[PASS]" in r_run.stderr
def test_python_cli_open(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    base = "https://dash10107.github.io/dsa-cheatsheet/"
    opened_urls: list[str] = []

    monkeypatch.setattr(
        "dsa_cli.cli.webbrowser.open",
        lambda url: opened_urls.append(url) or True,
    )

    # Exact ID with --print must NOT open browser
    assert cli_main(["open", "segtree", "--print"]) == 0
    out = capsys.readouterr().out.strip()
    assert out == f"{base}data-structures/segment-tree/"
    assert opened_urls == []

    # Prefix / short alias with --print before positional arg
    assert cli_main(["open", "--print", "bit"]) == 0
    out_bit = capsys.readouterr().out.strip()
    assert out_bit == f"{base}data-structures/fenwick-tree/"
    assert opened_urls == []

    # utils/ and cp-kit/ entries map cleanly to MkDocs Pages URLs
    assert cli_main(["open", "coord-compress", "--print"]) == 0
    assert capsys.readouterr().out.strip() == f"{base}utils/"
    assert cli_main(["open", "cp-starter", "--print"]) == 0
    assert capsys.readouterr().out.strip() == f"{base}cp-kit/"

    # Without --print, calls webbrowser.open
    assert cli_main(["open", "segtree"]) == 0
    assert capsys.readouterr().out.strip() == f"{base}data-structures/segment-tree/"
    assert opened_urls == [f"{base}data-structures/segment-tree/"]

    # Ambiguous prefix fails consistently
    assert cli_main(["open", "tree", "--print"]) == 1
    err = capsys.readouterr().err
    assert "Template 'tree' not found." in err
    assert "Did you mean:" in err

    # Unknown ID fails consistently
    assert cli_main(["open", "nonexistent-template-xyz", "--print"]) == 1
    err_none = capsys.readouterr().err
    assert "Template 'nonexistent-template-xyz' not found." in err_none


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_open() -> None:
    base = "https://dash10107.github.io/dsa-cheatsheet/"
    for argv, expected in (
        (["open", "segtree", "--print"], f"{base}data-structures/segment-tree/"),
        (["open", "bit", "--print"], f"{base}data-structures/fenwick-tree/"),
        (["open", "--print", "dsa-seg"], f"{base}data-structures/segment-tree/"),
        (["open", "coord-compress", "--print"], f"{base}utils/"),
        (["open", "cp-starter", "--print"], f"{base}cp-kit/"),
    ):
        py_res = _run_python_cli(*argv)
        node_res = _run_node_cli(*argv)
        assert py_res.returncode == node_res.returncode == 0
        py_out = _normalize_cli_output(py_res.stdout)
        node_out = _normalize_cli_output(node_res.stdout)
        assert py_out == node_out == expected
        assert py_out.startswith(base)

    for bad_query in ("tree", "nonexistent-template-xyz"):
        py_bad = _run_python_cli("open", bad_query, "--print")
        node_bad = _run_node_cli("open", bad_query, "--print")
        assert py_bad.returncode == node_bad.returncode == 1
        assert _normalize_cli_output(py_bad.stdout) == ""
        assert _normalize_cli_output(node_bad.stdout) == ""
        py_err = _normalize_cli_output(py_bad.stderr)
        node_err = _normalize_cli_output(node_bad.stderr)
        assert py_err == node_err
        assert f"Template '{bad_query}' not found." in py_err


@pytest.mark.parametrize(
    "run_cli",
    [
        _run_python_cli,
        pytest.param(
            _run_node_cli,
            marks=pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed"),
        ),
    ],
)
def test_cli_run_eps(tmp_path: Path, run_cli) -> None:
    sol = tmp_path / "A.py"
    sol.write_text("print(input())\n", encoding="utf-8")
    args = ("run", str(sol))
    (tmp_path / "input.txt").write_text("pi 3.1415926\n", encoding="utf-8")
    (tmp_path / "expected.txt").write_text("pi 3.141593\n", encoding="utf-8")

    exact = run_cli(*args)
    assert exact.returncode == 1 and "[FAIL]" in exact.stderr
    close = run_cli(*args, "--eps", "1e-6")
    assert close.returncode == 0 and "[PASS]" in close.stderr

    (tmp_path / "expected.txt").write_text("pi 3.14159260\n", encoding="utf-8")
    assert run_cli(*args, "--eps", "0").returncode == 0

    (tmp_path / "input.txt").write_text("10000000000000001\n", encoding="utf-8")
    (tmp_path / "expected.txt").write_text("10000000000000000\n", encoding="utf-8")
    rounded = run_cli(*args, "--eps", "1e-6")
    assert rounded.returncode == 1 and "[FAIL]" in rounded.stderr
    assert run_cli(*args, "--eps", "1").returncode == 0
    assert run_cli(*args, "--eps", "0.99999999999999999").returncode == 1

    (tmp_path / "input.txt").write_text("1 -.5 10000000000000001 1e2 0e999999999\n", encoding="utf-8")
    (tmp_path / "expected.txt").write_text("1.0 -5e-1 1.0000000000000001e16 100 0\n", encoding="utf-8")
    assert run_cli(*args, "--eps", "0").returncode == 0

    for separator in ("\x1c", "\x85", "\u2003", "\t"):
        (tmp_path / "input.txt").write_text(f"1{separator}2", encoding="utf-8")
        (tmp_path / "expected.txt").write_text("1 2", encoding="utf-8")
        assert run_cli(*args, "--eps", "0").returncode == 0
    long_token = "1" + "0" * 2000 + "e-2000"
    (tmp_path / "input.txt").write_text(long_token, encoding="utf-8")
    (tmp_path / "expected.txt").write_text(long_token, encoding="utf-8")
    assert run_cli(*args, "--eps", "0").returncode == 0

    for token in (long_token, "1." + "0" * 1100):
        (tmp_path / "input.txt").write_text(token, encoding="utf-8")
        (tmp_path / "expected.txt").write_text("1", encoding="utf-8")
        limited = run_cli(*args, "--eps", "0")
        assert limited.returncode == 1 and "1024-character comparison limit" in limited.stderr
        assert "[FAIL]" not in limited.stderr

    samples = [
        ("x -1.125 0", "x -1e0 0.0"),  # exactly at the absolute limit
        ("x 0.25", "x 0.15"),  # relative error too large
        ("x 1000", "x 1001"),  # absolute error too large
        ("x 1", "y 1"),  # text must match
        ("x 1", "x 1 2"),  # missing token
        ("1\ufeff2", "1 2"),
        ("1.0x", "1"),  # numeric prefix only
        ("NaN", "0"),
        ("1e999", "2e999"),  # both overflow to infinity
        ("1e-999999999", "0"),  # underflow must not silently match zero
    ]
    for i, (actual, expected) in enumerate(samples, 1):
        (tmp_path / f"input{i}.txt").write_text(actual, encoding="utf-8")
        (tmp_path / f"expected{i}.txt").write_text(expected, encoding="utf-8")
    result = run_cli(*args, "--all", "--eps", "0.125")
    assert result.returncode == 1
    assert "[PASS] A.py < input1.txt" in result.stderr
    for i in range(2, len(samples) + 1):
        assert f"[FAIL] A.py < input{i}.txt" in result.stderr

    for bad in (long_token, "-1", "nan", "inf", "1e999999999", "1e-999999999"):
        invalid = run_cli(*args, "--eps", bad)
        assert invalid.returncode == 1 and "Invalid --eps value" in invalid.stderr


def test_python_cli_run_timeout(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    slow = tmp_path / "slow.py"
    slow.write_text("import time\ntime.sleep(2.0)\n", encoding="utf-8")

    assert cli_main(["run", str(slow), "--timeout", "0.2"]) == 124
    err = capsys.readouterr().err
    assert "[TLE]" in err
    assert "0.2s" in err

    fast = tmp_path / "fast.py"
    fast.write_text("print(42)\n", encoding="utf-8")

    assert cli_main(["run", str(fast)]) == 0
    cap = capsys.readouterr()
    assert cap.out.strip() == "42"
    assert "[OK]" in cap.err

    assert cli_main(["run", str(fast), "--timeout", "2.0"]) == 0
    cap = capsys.readouterr()
    assert cap.out.strip() == "42"
    assert "[OK]" in cap.err

    for bad in ("0", "-1", "nan", "inf"):
        assert cli_main(["run", str(fast), "--timeout", bad]) == 1
        assert "Invalid --timeout value" in capsys.readouterr().err


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_node_cli_run_timeout(tmp_path: Path) -> None:
    slow = tmp_path / "slow.py"
    slow.write_text("import time\ntime.sleep(2.0)\n", encoding="utf-8")

    r_tle = _run_node_cli("run", str(slow), "--timeout", "0.2")
    assert r_tle.returncode == 124
    assert "[TLE]" in r_tle.stderr
    assert "0.2s" in r_tle.stderr

    fast = tmp_path / "fast.py"
    fast.write_text("print(42)\n", encoding="utf-8")

    r_ok = _run_node_cli("run", str(fast), "--timeout", "2.0")
    assert r_ok.returncode == 0
    assert r_ok.stdout.strip() == "42"
    assert "[OK]" in r_ok.stderr

    for bad in ("0", "-1", "abc"):
        r_bad = _run_node_cli("run", str(fast), "--timeout", bad)
        assert r_bad.returncode == 1
        assert "Invalid --timeout value" in r_bad.stderr


def test_python_cli_completion(capsys: pytest.CaptureFixture[str]) -> None:
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    template_ids = [item["id"] for item in registry["templates"]]
    assert template_ids

    shell_markers = {
        "bash": ("_dsa_completion()", "complete -o default -F _dsa_completion dsa", "compgen -W"),
        "zsh": ("#compdef dsa", "_dsa()", "compadd --", "compdef _dsa dsa"),
        "fish": ("complete -c dsa", "__fish_seen_subcommand_from"),
    }
    expected_cmds = (
        "init",
        "setup",
        "new",
        "listen",
        "run",
        "list",
        "search",
        "get",
        "diff",
        "info",
        "open",
        "snippets",
        "stress",
        "doctor",
        "completion",
    )

    for shell, markers in shell_markers.items():
        assert cli_main(["completion", shell]) == 0
        out = capsys.readouterr().out
        assert out.strip()
        for marker in markers:
            assert marker in out
        for cmd in expected_cmds:
            assert cmd in out
        for tid in template_ids:
            assert tid in out

    # Missing shell returns non-zero with usage message
    assert cli_main(["completion"]) == 1
    assert "Usage: dsa completion <bash|zsh|fish>" in capsys.readouterr().err

    # Unsupported shells return non-zero with error message
    for bad_shell in ("powershell", "tcsh"):
        assert cli_main(["completion", bad_shell]) == 1
        err = capsys.readouterr().err
        assert f"Unsupported shell '{bad_shell}'" in err
        assert "bash, zsh, fish" in err


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_completion() -> None:
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    template_ids = [item["id"] for item in registry["templates"]]

    for shell in ("bash", "zsh", "fish"):
        py_res = _run_python_cli("completion", shell)
        node_res = _run_node_cli("completion", shell)
        assert py_res.returncode == node_res.returncode == 0
        py_out = _normalize_cli_output(py_res.stdout)
        node_out = _normalize_cli_output(node_res.stdout)
        assert py_out == node_out
        assert "completion" in node_out
        for tid in template_ids:
            assert tid in node_out

    py_missing = _run_python_cli("completion")
    node_missing = _run_node_cli("completion")
    assert py_missing.returncode == node_missing.returncode == 1
    assert _normalize_cli_output(py_missing.stderr) == _normalize_cli_output(node_missing.stderr)
    assert "Usage: dsa completion <bash|zsh|fish>" in node_missing.stderr

    for bad_shell in ("powershell", "tcsh"):
        py_bad = _run_python_cli("completion", bad_shell)
        node_bad = _run_node_cli("completion", bad_shell)
        assert py_bad.returncode == node_bad.returncode == 1
        assert _normalize_cli_output(py_bad.stdout) == ""
        assert _normalize_cli_output(node_bad.stdout) == ""
        py_err = _normalize_cli_output(py_bad.stderr)
        node_err = _normalize_cli_output(node_bad.stderr)
        assert py_err == node_err


@pytest.mark.skipif(shutil.which("bash") is None, reason="Bash not installed")
def test_bash_completion_handles_lang_option_and_keeps_filename_fallback() -> None:
    script = _generate_completion("bash", ["graphs"])
    for words, current, expected in (
        ("dsa get --lang cpp graph", 4, ["graphs"]),
        ("dsa get --lang cpp", 3, []),
        ("dsa diff -l py graph", 4, ["graphs"]),
        ("dsa diff graphs solution", 3, []),
    ):
        result = subprocess.run(
            [
                "bash",
                "-c",
                script
                + f"\nCOMP_WORDS=({words}); COMP_CWORD={current}; "
                + '_dsa_completion; printf "%s" "${COMPREPLY[@]}"',
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        assert result.stdout.splitlines() == expected


@pytest.mark.skipif(shutil.which("zsh") is None, reason="Zsh not installed")
def test_zsh_diff_completes_templates_then_files() -> None:
    script = (
        "compdef() { :; }\n"
        'compadd() { print -r -- "$2"; }\n'
        "_files() { print -r -- files; }\n"
        + _generate_completion("zsh", ["graphs"])
        + '\nwords=(dsa diff ""); CURRENT=3; _dsa\n'
        + 'words=(dsa diff graphs ""); CURRENT=4; _dsa\n'
        + 'words=(dsa diff -l py graphs ""); CURRENT=6; _dsa\n'
        + 'words=(dsa diff --lang ""); CURRENT=4; _dsa\n'
    )
    result = subprocess.run(["zsh", "-f", "-c", script], capture_output=True, text=True, check=True)
    assert result.stdout.splitlines() == ["graphs", "files", "files"]


@pytest.mark.skipif(shutil.which("fish") is None, reason="Fish not installed")
def test_fish_diff_completes_templates_then_files(tmp_path: Path) -> None:
    (tmp_path / "solution.py").touch()
    script = _generate_completion("fish", ["graphs"])
    for command, expected in (
        ("dsa diff ", "graphs"),
        ("dsa diff --lang py ", "graphs"),
        ("dsa diff graphs ", "solution.py"),
        ("dsa diff -l py graphs ", "solution.py"),
        ("dsa diff graphs --lang=py ", "solution.py"),
    ):
        result = subprocess.run(
            ["fish", "--no-config", "-c", script + f"\ncomplete -C '{command}'"],
            cwd=tmp_path,
            capture_output=True,
            text=True,
            check=True,
        )
        assert [line.split("\t")[0] for line in result.stdout.splitlines()] == [expected]


def test_completion_treats_template_ids_as_shell_data() -> None:
    template_id = "graphs$(printf INJECTED >&2)"
    bash = _generate_completion("bash", [template_id])
    fish = _generate_completion("fish", [template_id])

    result = subprocess.run(
        [
            "bash",
            "-c",
            bash
            + '\nCOMP_WORDS=(dsa get graph); COMP_CWORD=2; '
            + '_dsa_completion',
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "INJECTED" not in result.stderr
    assert "set -l __dsa_templates 'graphs$(printf INJECTED >&2)'" in fish


def test_parse_problems_from_markdown() -> None:
    sample = """
## Curated Problem Ladder
- [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) (Medium)
- [743. Duplicate](https://leetcode.com/problems/network-delay-time/)
- [CSES — Shortest Routes I](https://cses.fi/problemset/task/1671)
- [Codeforces 20C — Dijkstra?](https://codeforces.com/problemset/problem/20/C)
- [AtCoder Z](https://atcoder.jp/contests/dp/tasks/dp_z)
- [SPOJ QTREE](https://www.spoj.com/problems/QTREE/)
- [Library Checker](https://judge.yosupo.jp/problem/vertex_add_path_sum)
- [LeetCode Discuss](https://leetcode.com/discuss/general-discussion/657507/)
- [CF Edu](https://codeforces.com/edu/course/2/lesson/4)
- [Local template](./template.py)
"""
    parsed = _parse_problems_from_markdown(sample, topic="graphs", readme="algorithms/graphs/README.md")
    assert [p["platform"] for p in parsed] == [
        "LeetCode",
        "CSES",
        "Codeforces",
        "AtCoder",
        "SPOJ",
        "Library Checker",
    ]
    assert parsed[0]["title"] == "743. Network Delay Time"
    assert parsed[0]["topic"] == "graphs"
    assert parsed[0]["readme"] == "algorithms/graphs/README.md"
    assert all("/discuss/" not in p["url"] and "/edu/" not in p["url"] for p in parsed)


def test_python_cli_random_and_errors(capsys: pytest.CaptureFixture[str]) -> None:
    # No topic filter
    assert cli_main(["random"]) == 0
    out_any = capsys.readouterr().out
    assert "Topic:" in out_any and "Problem:" in out_any and "URL:" in out_any

    # Deterministic --seed selection
    assert cli_main(["random", "--seed", "42"]) == 0
    first = capsys.readouterr().out
    assert cli_main(["random", "--seed", "42"]) == 0
    second = capsys.readouterr().out
    assert first == second

    # Topic filter (exact slug, template alias)
    assert cli_main(["random", "graphs", "--seed", "7"]) == 0
    out_graphs = capsys.readouterr().out
    assert "Topic:      graphs" in out_graphs
    assert "README:     algorithms/graphs/README.md" in out_graphs

    assert cli_main(["random", "dp", "--seed", "3"]) == 0
    out_dp = capsys.readouterr().out
    assert "Topic:      dp" in out_dp
    assert "README:     algorithms/dp/README.md" in out_dp

    assert cli_main(["random", "bit", "--seed", "1"]) == 0
    out_bit = capsys.readouterr().out
    assert "Topic:      fenwick-tree" in out_bit
    assert "README:     data-structures/fenwick-tree/README.md" in out_bit

    # Unknown topic filter and topic without problem links
    for bad_topic in ("no-such-topic-xyz", "utils"):
        assert cli_main(["random", bad_topic]) == 1
        err = capsys.readouterr().err
        assert f"No curated problems found for topic '{bad_topic}'." in err
        assert "Available topics:" in err

    # Invalid --seed values
    for bad_seed in ("abc", "1.5", ""):
        assert cli_main(["random", "--seed", bad_seed]) == 1
        err = capsys.readouterr().err
        assert f"Invalid --seed value '{bad_seed}'. Must be an integer." in err


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_random() -> None:
    cases = [
        ["random", "--seed", "0"],
        ["random", "--seed", "42"],
        ["random", "--seed", "-7"],
        ["random", "--seed", "12345678901234567890"],
        ["random", "graphs", "--seed", "19"],
        ["random", "dp", "--seed", "3"],
        ["random", "bit", "--seed", "1"],
    ]
    for argv in cases:
        py_res = _run_python_cli(*argv)
        node_res = _run_node_cli(*argv)
        assert py_res.returncode == node_res.returncode == 0
        py_out = _normalize_cli_output(py_res.stdout)
        node_out = _normalize_cli_output(node_res.stdout)
        assert py_out == node_out, f"Mismatch for {argv}:\nPY:\n{py_out}\nNODE:\n{node_out}"

    # Error parity: unknown topic and invalid --seed
    for bad_argv in (
        ["random", "no-such-topic-xyz"],
        ["random", "utils"],
        ["random", "--seed", "abc"],
        ["random", "--seed", "1.5"],
    ):
        py_res = _run_python_cli(*bad_argv)
        node_res = _run_node_cli(*bad_argv)
        assert py_res.returncode == node_res.returncode == 1
        assert _normalize_cli_output(py_res.stdout) == ""
        assert _normalize_cli_output(node_res.stdout) == ""
        assert _normalize_cli_output(py_res.stderr) == _normalize_cli_output(node_res.stderr)
@pytest.mark.parametrize(
    ("system", "available", "expected_cmds"),
    [
        ("Darwin", {"pbcopy"}, [["pbcopy"]]),
        ("Windows", {"clip"}, [["clip"]]),
        ("Linux", {"wl-copy"}, [["wl-copy"]]),
        ("Linux", {"xclip"}, [["xclip", "-selection", "clipboard"]]),
        ("Linux", {"xsel"}, [["xsel", "--clipboard", "--input"]]),
    ],
)
def test_copy_to_clipboard_selects_os_utility(
    monkeypatch: pytest.MonkeyPatch,
    system: str,
    available: set[str],
    expected_cmds: list[list[str]],
) -> None:
    calls: list[tuple[list[str], str | bytes, bool, str | None]] = []

    monkeypatch.setattr(cli_mod.platform, "system", lambda: system)
    monkeypatch.setattr(
        cli_mod.shutil,
        "which",
        lambda name: f"/usr/bin/{name}" if name in available else None,
    )

    def fake_run(cmd, *, input=None, text=False, encoding=None, capture_output=False):
        calls.append((list(cmd), input, text, encoding))
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(cli_mod.subprocess, "run", fake_run)

    assert copy_to_clipboard("class FenwickTree:\n    pass\n") is True
    assert [c[0] for c in calls] == expected_cmds
    if system == "Windows":
        assert calls[0][1] == "class FenwickTree:\n    pass\n".encode("utf-16le")
        assert calls[0][2:] == (False, None)
    else:
        assert calls[0][1] == "class FenwickTree:\n    pass\n"
        assert calls[0][2:] == (True, "utf-8")


def test_copy_to_clipboard_linux_falls_back_when_utility_fails(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[list[str]] = []

    monkeypatch.setattr(cli_mod.platform, "system", lambda: "Linux")
    monkeypatch.setattr(
        cli_mod.shutil,
        "which",
        lambda name: f"/usr/bin/{name}" if name in {"wl-copy", "xclip", "xsel"} else None,
    )

    def fake_run(cmd, **_kwargs):
        calls.append(list(cmd))
        if cmd[0] == "wl-copy":
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="no display")
        if cmd[0] == "xclip":
            raise OSError("failed to exec")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(cli_mod.subprocess, "run", fake_run)

    assert copy_to_clipboard("hello") is True
    assert calls == [
        ["wl-copy"],
        ["xclip", "-selection", "clipboard"],
        ["xsel", "--clipboard", "--input"],
    ]


@pytest.mark.parametrize("flag", ["--copy", "-c"])
def test_python_cli_get_copy_flags_succeed(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    flag: str,
) -> None:
    copied: list[str] = []

    monkeypatch.setattr(cli_mod.platform, "system", lambda: "Darwin")
    monkeypatch.setattr(
        cli_mod.shutil, "which", lambda name: "/usr/bin/pbcopy" if name == "pbcopy" else None
    )

    def fake_run(cmd, *, input=None, **_kwargs):
        copied.append(input)
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(cli_mod.subprocess, "run", fake_run)

    assert cli_main(["get", "fenwick", "--lang", "py", flag]) == 0
    captured = capsys.readouterr()
    assert "Copied fenwick (py) to clipboard!" in captured.out
    assert captured.err == ""
    assert len(copied) == 1
    assert "class FenwickTree" in copied[0]
    assert 'if __name__ == "__main__":' not in copied[0]


@pytest.mark.parametrize(
    ("system", "expected_hint"),
    [
        ("Darwin", "tried: pbcopy"),
        ("Windows", "tried: clip"),
        ("Linux", "tried: wl-copy, xclip, xsel"),
    ],
)
def test_python_cli_get_copy_missing_utility_errors(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    system: str,
    expected_hint: str,
) -> None:
    monkeypatch.setattr(cli_mod.platform, "system", lambda: system)
    monkeypatch.setattr(cli_mod.shutil, "which", lambda _name: None)

    assert cli_main(["get", "fenwick", "--lang", "py", "--copy"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "No working clipboard utility found" in captured.err
    assert expected_hint in captured.err
    assert "omit --copy" in captured.err


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_node_cli_get_copy_missing_utility_errors() -> None:
    node = shutil.which("node")
    assert node is not None
    # Empty PATH guarantees no clipboard utility binary can be found on any OS.
    env = {**os.environ, "PATH": "", "PYTHONUTF8": "1"}
    res = subprocess.run(
        [node, str(ROOT / "bin" / "dsa.mjs"), "get", "fenwick", "--lang", "py", "-c"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    assert res.returncode == 1
    assert res.stdout == ""
    assert "No working clipboard utility found" in res.stderr
    assert "omit --copy" in res.stderr


_TIMING_RE = re.compile(r"\b\d+\.\d+ ms\b")


def _mask_timing(text: str) -> str:
    return _TIMING_RE.sub("<MS> ms", _normalize_cli_output(text))


def test_python_cli_run_all_numeric_sort_and_fallback(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    sol = tmp_path / "A.py"
    sol.write_text("import sys\nprint(sys.stdin.read().strip())\n", encoding="utf-8")

    # Fallback: no numbered files -> uses input.txt / expected.txt
    (tmp_path / "input.txt").write_text("fallback\n", encoding="utf-8")
    (tmp_path / "expected.txt").write_text("fallback\n", encoding="utf-8")
    assert cli_main(["run", str(sol), "--all"]) == 0
    cap = capsys.readouterr()
    assert cap.out.strip() == "fallback"
    assert "[PASS] A.py < input.txt matched expected.txt" in cap.err
    assert "[SUMMARY] 1/1 passed" in cap.err

    # Numbered files take precedence over input.txt and sort numerically (2 < 9 < 10)
    for idx in (10, 2, 9, 1):
        (tmp_path / f"input{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")
        if idx != 9:  # leave sample 9 without expected9.txt to test [OK]
            (tmp_path / f"expected{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")

    assert cli_main(["run", str(sol), "--all"]) == 0
    cap = capsys.readouterr()
    assert cap.out.strip().splitlines() == ["1", "2", "9", "10"]
    assert "input.txt" not in cap.err
    err_lines = cap.err.strip().splitlines()
    pass_lines = [line for line in err_lines if line.startswith(("[PASS]", "[OK]"))]
    assert len(pass_lines) == 4
    assert "< input1.txt matched expected1.txt" in pass_lines[0]
    assert "< input2.txt matched expected2.txt" in pass_lines[1]
    assert pass_lines[2].startswith("[OK] A.py < input9.txt finished in")
    assert "< input10.txt matched expected10.txt" in pass_lines[3]
    assert err_lines[-1] == "[SUMMARY] 4/4 passed"

    # Failing case returns nonzero and still runs remaining samples
    (tmp_path / "expected2.txt").write_text("wrong\n", encoding="utf-8")
    assert cli_main(["run", str(sol), "--all"]) == 1
    cap = capsys.readouterr()
    assert cap.out.strip().splitlines() == ["1", "2", "9", "10"]
    assert "[FAIL] A.py < input2.txt differed from expected2.txt" in cap.err
    assert "[PASS] A.py < input10.txt matched expected10.txt" in cap.err
    assert "[SUMMARY] 3/4 passed, 1 failed" in cap.err


def test_python_cli_run_all_handles_runtime_error_and_continues(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    sol = tmp_path / "A.py"
    sol.write_text(
        "import sys\nval = sys.stdin.read().strip()\nif val == 'boom':\n    raise SystemExit(7)\nprint(val)\n",
        encoding="utf-8",
    )
    (tmp_path / "input1.txt").write_text("boom\n", encoding="utf-8")
    (tmp_path / "expected1.txt").write_text("boom\n", encoding="utf-8")
    (tmp_path / "input2.txt").write_text("ok\n", encoding="utf-8")
    (tmp_path / "expected2.txt").write_text("ok\n", encoding="utf-8")

    assert cli_main(["run", str(sol), "--all"]) == 1
    cap = capsys.readouterr()
    assert "[RUNTIME ERROR] A.py < input1.txt exited with code 7" in cap.err
    assert "[PASS] A.py < input2.txt matched expected2.txt" in cap.err
    assert "[SUMMARY] 1/2 passed, 1 failed" in cap.err


@pytest.mark.parametrize(
    ("filename", "compiler_tool", "expected_compiler_calls"),
    [
        ("A.cpp", "g++", 1),
        ("Main.java", "javac", 1),
    ],
)
def test_python_cli_run_all_compiles_once(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    filename: str,
    compiler_tool: str,
    expected_compiler_calls: int,
) -> None:
    sol = tmp_path / filename
    sol.write_text("// stub\n", encoding="utf-8")
    for idx in (1, 2, 10):
        (tmp_path / f"input{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")
        (tmp_path / f"expected{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")

    monkeypatch.setattr(
        runner.shutil,
        "which",
        lambda name, *a, **kw: f"/usr/bin/{name}" if name in {"g++", "javac", "java"} else None,
    )

    calls: list[tuple[list[str], str | None]] = []

    def fake_run(cmd, *, input=None, **_kwargs):
        calls.append((list(cmd), input))
        if input is None:
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout=input, stderr="")

    monkeypatch.setattr(runner.subprocess, "run", fake_run)

    assert cli_main(["run", str(sol), "--all"]) == 0
    cap = capsys.readouterr()
    assert cap.out.strip().splitlines() == ["1", "2", "10"]
    assert "[SUMMARY] 3/3 passed" in cap.err

    compile_calls = [cmd for cmd, inp in calls if inp is None and compiler_tool in cmd[0]]
    exec_calls = [inp for _cmd, inp in calls if inp is not None]
    assert len(compile_calls) == expected_compiler_calls
    assert exec_calls == ["1\n", "2\n", "10\n"]


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_run_all(tmp_path: Path) -> None:
    sol = tmp_path / "A.py"
    sol.write_text("import sys\nprint(sys.stdin.read().strip())\n", encoding="utf-8")

    for idx in (10, 2, 1, 9):
        (tmp_path / f"input{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")
        if idx != 9:
            (tmp_path / f"expected{idx}.txt").write_text(f"{idx}\n", encoding="utf-8")

    # All pass parity
    py_pass = _run_python_cli("run", str(sol), "--all")
    node_pass = _run_node_cli("run", str(sol), "--all")
    assert py_pass.returncode == node_pass.returncode == 0
    assert _normalize_cli_output(py_pass.stdout) == _normalize_cli_output(node_pass.stdout)
    assert _mask_timing(py_pass.stderr) == _mask_timing(node_pass.stderr)

    # Mixed pass/fail parity
    (tmp_path / "expected2.txt").write_text("999\n", encoding="utf-8")
    py_fail = _run_python_cli("run", str(sol), "--all")
    node_fail = _run_node_cli("run", str(sol), "--all")
    assert py_fail.returncode == node_fail.returncode == 1
    assert _normalize_cli_output(py_fail.stdout) == _normalize_cli_output(node_fail.stdout)
    assert _mask_timing(py_fail.stderr) == _mask_timing(node_fail.stderr)

    # Fallback to single input.txt / expected.txt parity
    fb_dir = tmp_path / "fallback"
    fb_dir.mkdir()
    fb_sol = fb_dir / "A.py"
    fb_sol.write_text("import sys\nprint(sys.stdin.read().strip())\n", encoding="utf-8")
    (fb_dir / "input.txt").write_text("hello\n", encoding="utf-8")
    (fb_dir / "expected.txt").write_text("hello\n", encoding="utf-8")

    py_fb = _run_python_cli("run", str(fb_sol), "--all")
    node_fb = _run_node_cli("run", str(fb_sol), "--all")
    assert py_fb.returncode == node_fb.returncode == 0
    assert _normalize_cli_output(py_fb.stdout) == _normalize_cli_output(node_fb.stdout)
    assert _mask_timing(py_fb.stderr) == _mask_timing(node_fb.stderr)


def test_python_cli_stats_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["stats", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    templates = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["templates"]
    assert data["total"] == len(templates)
    assert sum(data["categories"].values()) == len(templates)
    assert data["languages"]["java"] == sum("java" in t["files"] for t in templates)


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js not installed")
def test_python_node_cli_parity_stats() -> None:
    for argv in (["stats"], ["stats", "--json"]):
        py_res = _run_python_cli(*argv)
        node_res = _run_node_cli(*argv)
        assert py_res.returncode == node_res.returncode == 0
        assert py_res.stdout.splitlines() == node_res.stdout.splitlines()