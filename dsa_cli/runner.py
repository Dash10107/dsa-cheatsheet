"""Zero-friction local runner (`dsa run A.py` / `dsa run A.cpp` / `dsa run A.java`)."""

from __future__ import annotations

import math
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PYPY_MISSING_HINT = (
    "[pypy] pypy3 not found on PATH; running with CPython instead (timings will be slower).\n"
    "Install PyPy 3 from https://pypy.org/download.html "
    "(or: `brew install pypy3`, `sudo apt install pypy3`, `conda install -c conda-forge pypy`).\n"
    "Run `dsa doctor` to check your setup."
)


def _normalize(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def run_solution(
    file_path: Path,
    input_file: Path | None = None,
    expected_file: Path | None = None,
    use_pypy: bool = False,
    timeout: float = 5.0,
) -> int:
    """
    Compile (if C++/Java) and execute a contest solution against stdin or `input.txt`,
    printing elapsed time in milliseconds and optional PASS/FAIL diff against `expected.txt`.
    """
    if not math.isfinite(timeout) or timeout <= 0:
        print(f"Invalid --timeout value '{timeout}'. Must be a positive number of seconds.", file=sys.stderr)
        return 1

    if not file_path.exists():
        print(f"File not found: {file_path}", file=sys.stderr)
        return 1

    ext = file_path.suffix.lower()
    if ext not in {".py", ".cpp", ".cc", ".cxx", ".java"}:
        print(f"Unsupported file extension '{ext}'. Use .py, .cpp, or .java.", file=sys.stderr)
        return 1

    # Auto-detect sibling input.txt / expected.txt if not explicitly specified
    auto_in = file_path.parent / "input.txt"
    if input_file is None and auto_in.exists():
        input_file = auto_in

    auto_exp = file_path.parent / "expected.txt"
    if expected_file is None and auto_exp.exists():
        expected_file = auto_exp

    stdin_data = input_file.read_text(encoding="utf-8") if input_file and input_file.exists() else None

    with tempfile.TemporaryDirectory(prefix="dsa_run_") as tmpdir:
        tmp = Path(tmpdir)
        if ext == ".py":
            interpreter = sys.executable
            if use_pypy:
                pypy = shutil.which("pypy3")
                if pypy:
                    interpreter = pypy
                else:
                    print(PYPY_MISSING_HINT, file=sys.stderr)
            run_cmd = [interpreter, str(file_path)]
        elif ext in {".cpp", ".cc", ".cxx"}:
            compiler = shutil.which("g++") or shutil.which("clang++")
            if not compiler:
                print("C++ compiler (g++/clang++) not found. Run `dsa doctor` for setup help.", file=sys.stderr)
                return 1
            binary = tmp / "solution_bin"
            comp = subprocess.run(
                [compiler, "-std=c++20", "-O2", "-Wall", "-Wextra", "-DLOCAL", str(file_path), "-o", str(binary)],
                capture_output=True,
                text=True,
            )
            if comp.returncode != 0:
                print(f"[COMPILE ERROR] {file_path.name}:\n{comp.stderr}", file=sys.stderr)
                return comp.returncode
            if comp.stderr.strip():
                print(f"[warnings]\n{comp.stderr.strip()}", file=sys.stderr)
            run_cmd = [str(binary)]
        else:  # .java
            if not shutil.which("javac") or not shutil.which("java"):
                print("JDK (javac/java) not found. Run `dsa doctor` for setup help.", file=sys.stderr)
                return 1
            comp = subprocess.run(
                ["javac", "-d", str(tmp), str(file_path)],
                capture_output=True,
                text=True,
            )
            if comp.returncode != 0:
                print(f"[COMPILE ERROR] {file_path.name}:\n{comp.stderr}", file=sys.stderr)
                return comp.returncode
            run_cmd = ["java", "-cp", str(tmp), file_path.stem]

        start = time.perf_counter()
        try:
            proc = subprocess.run(
                run_cmd,
                input=stdin_data,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            print(f"[TLE] {file_path.name} exceeded {timeout:.1f}s timeout.", file=sys.stderr)
            return 124
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        if proc.stderr:
            sys.stderr.write(proc.stderr)
        if proc.stdout:
            sys.stdout.write(proc.stdout)
            if not proc.stdout.endswith("\n"):
                sys.stdout.write("\n")

        if proc.returncode != 0:
            print(f"[RUNTIME ERROR] {file_path.name} exited with code {proc.returncode} ({elapsed_ms:.1f} ms)", file=sys.stderr)
            return proc.returncode

        src_note = f" < {input_file.name}" if input_file else ""
        if expected_file and expected_file.exists():
            expected_txt = expected_file.read_text(encoding="utf-8")
            if _normalize(proc.stdout) == _normalize(expected_txt):
                print(f"[PASS] {file_path.name}{src_note} matched {expected_file.name} ({elapsed_ms:.1f} ms)", file=sys.stderr)
                return 0
            print(f"[FAIL] {file_path.name}{src_note} differed from {expected_file.name} ({elapsed_ms:.1f} ms)", file=sys.stderr)
            print(f"--- expected ---\n{expected_txt.strip()}", file=sys.stderr)
            print(f"--- actual ---\n{proc.stdout.strip()}", file=sys.stderr)
            return 1

        print(f"[OK] {file_path.name}{src_note} finished in {elapsed_ms:.1f} ms", file=sys.stderr)
        return 0
