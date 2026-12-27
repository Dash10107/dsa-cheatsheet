"""Zero-friction local runner (`dsa run A.py` / `dsa run A.cpp` / `dsa run A.java`)."""

from __future__ import annotations

import math
import re
import shutil
import subprocess
import sys
import tempfile
import time
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

_SAMPLE_INPUT_RE = re.compile(r"^input(\d+)\.txt$")
_DECIMAL_RE = re.compile(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+))(?:[eE][+-]?\d+)?", re.ASCII)

PYPY_MISSING_HINT = (
    "[pypy] pypy3 not found on PATH; running with CPython instead (timings will be slower).\n"
    "Install PyPy 3 from https://pypy.org/download.html "
    "(or: `brew install pypy3`, `sudo apt install pypy3`, `conda install -c conda-forge pypy`).\n"
    "Run `dsa doctor` to check your setup."
)


def _normalize(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def _decimal_ratio(token: str) -> Fraction | None:
    # Bound exact arithmetic even when the exponent offsets a long mantissa.
    if len(token) > 1024:
        return None
    match = _DECIMAL_RE.fullmatch(token)
    if not match:
        return None
    # Only use float to bound the exponent before expanding powers of ten.
    approximate = float(token)
    if not math.isfinite(approximate):
        return None
    if approximate == 0:
        return None if re.search("[1-9]", match[1]) else Fraction(0)
    return Fraction(Decimal(token))


def _outputs_match(actual: str, expected: str, eps: Fraction | None) -> bool:
    if eps is None:
        return _normalize(actual) == _normalize(expected)

    actual_tokens, expected_tokens = actual.split(), expected.split()
    if len(actual_tokens) != len(expected_tokens):
        return False
    for left, right in zip(actual_tokens, expected_tokens, strict=True):
        if left == right:
            continue
        if any(len(token) > 1024 and _DECIMAL_RE.fullmatch(token) for token in (left, right)):
            raise OverflowError("decimal token exceeds the 1024-character comparison limit")
        a, b = _decimal_ratio(left), _decimal_ratio(right)
        if a is None or b is None:
            return False
        abs_err = abs(a - b)
        if abs_err > eps or abs_err > eps * max(abs(a), abs(b)):
            return False
    return True


def discover_samples(solution_dir: Path) -> list[tuple[Path | None, Path | None]]:
    """
    Auto-detect numbered sibling sample files (`input1.txt`, `input2.txt`, ...)
    sorted numerically by index and paired with optional `expectedN.txt`.
    Falls back to `input.txt` / `expected.txt` when no numbered samples exist.
    """
    numbered: list[tuple[int, str, Path, Path | None]] = []
    for entry in solution_dir.iterdir():
        if not entry.is_file():
            continue
        match = _SAMPLE_INPUT_RE.match(entry.name)
        if not match:
            continue
        num_str = match.group(1)
        exp_candidate = solution_dir / f"expected{num_str}.txt"
        exp_file = exp_candidate if exp_candidate.is_file() else None
        numbered.append((int(num_str), entry.name, entry, exp_file))

    if numbered:
        numbered.sort(key=lambda item: (item[0], item[1]))
        return [(inp, exp) for _, _, inp, exp in numbered]

    auto_in = solution_dir / "input.txt"
    auto_exp = solution_dir / "expected.txt"
    in_file = auto_in if auto_in.is_file() else None
    exp_file = auto_exp if auto_exp.is_file() else None
    return [(in_file, exp_file)]


def _execute_sample(
    run_cmd: list[str],
    file_name: str,
    input_file: Path | None,
    expected_file: Path | None,
    timeout: float,
    include_src_in_errors: bool = False,
    eps: Fraction | None = None,
) -> int:
    """Execute one compiled/interpreted solution command against a single sample pair."""
    stdin_data = input_file.read_text(encoding="utf-8") if input_file and input_file.exists() else None
    src_note = f" < {input_file.name}" if input_file else ""
    err_src = src_note if include_src_in_errors else ""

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
        print(f"[TLE] {file_name}{err_src} exceeded {timeout:.1f}s timeout.", file=sys.stderr)
        return 124
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    if proc.stderr:
        sys.stderr.write(proc.stderr)
    if proc.stdout:
        sys.stdout.write(proc.stdout)
        if not proc.stdout.endswith("\n"):
            sys.stdout.write("\n")

    if proc.returncode != 0:
        print(
            f"[RUNTIME ERROR] {file_name}{err_src} exited with code {proc.returncode} ({elapsed_ms:.1f} ms)",
            file=sys.stderr,
        )
        return proc.returncode

    if expected_file and expected_file.exists():
        expected_txt = expected_file.read_text(encoding="utf-8")
        try:
            matches = _outputs_match(proc.stdout, expected_txt, eps)
        except OverflowError as error:
            print(f"[ERROR] {file_name}{src_note}: {error}", file=sys.stderr)
            return 1
        if matches:
            print(f"[PASS] {file_name}{src_note} matched {expected_file.name} ({elapsed_ms:.1f} ms)", file=sys.stderr)
            return 0
        print(f"[FAIL] {file_name}{src_note} differed from {expected_file.name} ({elapsed_ms:.1f} ms)", file=sys.stderr)
        print(f"--- expected ---\n{expected_txt.strip()}", file=sys.stderr)
        print(f"--- actual ---\n{proc.stdout.strip()}", file=sys.stderr)
        return 1

    print(f"[OK] {file_name}{src_note} finished in {elapsed_ms:.1f} ms", file=sys.stderr)
    return 0


def run_solution(
    file_path: Path,
    input_file: Path | None = None,
    expected_file: Path | None = None,
    use_pypy: bool = False,
    timeout: float = 5.0,
    run_all: bool = False,
    eps: str | float | None = None,
) -> int:
    """
    Compile (if C++/Java) and execute a contest solution against stdin, `input.txt`,
    or all numbered sibling samples (`--all`), printing elapsed time in milliseconds
    and optional PASS/FAIL diff against `expected.txt` / `expectedN.txt`.
    """
    if not math.isfinite(timeout) or timeout <= 0:
        print(f"Invalid --timeout value '{timeout}'. Must be a positive number of seconds.", file=sys.stderr)
        return 1

    tolerance = _decimal_ratio(str(eps)) if eps is not None else None
    if eps is not None and (tolerance is None or tolerance < 0):
        print(f"Invalid --eps value '{eps}'. Use a non-negative decimal within the floating-point range.", file=sys.stderr)
        return 1

    if not file_path.exists():
        print(f"File not found: {file_path}", file=sys.stderr)
        return 1

    ext = file_path.suffix.lower()
    if ext not in {".py", ".cpp", ".cc", ".cxx", ".java"}:
        print(f"Unsupported file extension '{ext}'. Use .py, .cpp, or .java.", file=sys.stderr)
        return 1

    if run_all:
        samples = discover_samples(file_path.parent)
    else:
        # Auto-detect sibling input.txt / expected.txt if not explicitly specified
        auto_in = file_path.parent / "input.txt"
        if input_file is None and auto_in.exists():
            input_file = auto_in

        auto_exp = file_path.parent / "expected.txt"
        if expected_file is None and auto_exp.exists():
            expected_file = auto_exp

        samples = [(input_file, expected_file)]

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

        if not run_all:
            inp, exp = samples[0]
            return _execute_sample(run_cmd, file_path.name, inp, exp, timeout, eps=tolerance)

        passed = 0
        failed = 0
        for inp, exp in samples:
            rc = _execute_sample(
                run_cmd,
                file_path.name,
                inp,
                exp,
                timeout,
                include_src_in_errors=True,
                eps=tolerance,
            )
            if rc == 0:
                passed += 1
            else:
                failed += 1

        total = len(samples)
        if failed == 0:
            print(f"[SUMMARY] {passed}/{total} passed", file=sys.stderr)
            return 0
        print(f"[SUMMARY] {passed}/{total} passed, {failed} failed", file=sys.stderr)
        return 1
