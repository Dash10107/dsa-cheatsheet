#!/usr/bin/env python3
"""
Run C++ templates against the official test data of Library Checker (https://judge.yosupo.jp).

Each file in `verify/` solves one Library Checker problem using one template. Its first lines say
which problem and which template:

    // problem: point_add_range_sum
    // template: data-structures/fenwick-tree/template.cpp

For each file, this script generates the problem's tests with the Library Checker generators,
compiles the template (with its smoke-test `main` removed, as `dsa get` does) followed by the
solution, runs every test, and grades the output with the problem's own checker. Nothing is
submitted to the online judge.

Usage:
    python3 scripts/verify_judge.py                    # all files in verify/
    python3 scripts/verify_judge.py unionfind lca      # selected problems
    python3 scripts/verify_judge.py --checker-dir PATH # reuse an existing checkout
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFY_DIR = ROOT / "verify"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_registry import strip_smoke_main  # noqa: E402

LIBRARY_CHECKER_REPO = "https://github.com/yosupo06/library-checker-problems.git"
# Pinned so results are reproducible; update deliberately.
LIBRARY_CHECKER_COMMIT = "6a94d97d96c5857de0c4b2a96ff85b49062ce9d3"
DEFAULT_CHECKER_DIR = ROOT / ".cache" / "library-checker-problems"
CXX_FLAGS = ["-std=c++20", "-O2"]


@dataclass
class Result:
    problem: str
    template: str
    passed: int = 0
    total: int = 0
    slowest_ms: float = 0.0
    failures: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.total > 0 and not self.failures


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, **kwargs)


def unlimited_stack() -> None:
    """Library Checker runs solutions with an unlimited stack; mirror that where the OS allows."""
    try:
        import resource

        _, hard = resource.getrlimit(resource.RLIMIT_STACK)
        resource.setrlimit(resource.RLIMIT_STACK, (hard, hard))
    except (ImportError, ValueError, OSError):
        pass


def ensure_checkout(path: Path) -> None:
    if (path / "generate.py").exists():
        return
    path.mkdir(parents=True, exist_ok=True)
    run(["git", "init", "-q"], cwd=path)
    run(["git", "remote", "add", "origin", LIBRARY_CHECKER_REPO], cwd=path)
    run(["git", "fetch", "-q", "--depth", "1", "origin", LIBRARY_CHECKER_COMMIT], cwd=path)
    run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=path)


def parse_header(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    problem = re.search(r"^// problem: (\S+)", text, re.M)
    template = re.search(r"^// template: (\S+)", text, re.M)
    if not problem or not template:
        raise SystemExit(f"{path.name}: needs '// problem:' and '// template:' header lines")
    return problem.group(1), template.group(1)


def find_problem_dir(checker_dir: Path, problem: str) -> Path:
    matches = [p.parent for p in checker_dir.glob(f"*/{problem}/info.toml")]
    if len(matches) != 1:
        raise SystemExit(f"Library Checker problem '{problem}' not found in {checker_dir}")
    return matches[0]


def time_limit(problem_dir: Path) -> float:
    match = re.search(r"^timelimit\s*=\s*([\d.]+)", (problem_dir / "info.toml").read_text(), re.M)
    return float(match.group(1)) if match else 5.0


def verify(test_file: Path, checker_dir: Path, workdir: Path, slack: float) -> Result:
    problem, template = parse_header(test_file)
    result = Result(problem, template)
    problem_dir = find_problem_dir(checker_dir, problem)

    print(f"[judge] {problem}: generating tests", flush=True)
    run(
        [sys.executable, "generate.py", "-p", problem],
        cwd=checker_dir,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        preexec_fn=unlimited_stack if os.name == "posix" else None,
    )

    template_code = strip_smoke_main((ROOT / template).read_text(encoding="utf-8"), "cpp")
    source = workdir / f"{problem}.cpp"
    source.write_text(f"{template_code}\n\n// ---- {test_file.name} ----\n{test_file.read_text()}")
    binary = workdir / problem
    compiler = os.environ.get("CXX", "g++")
    compiled = subprocess.run(
        [compiler, *CXX_FLAGS, str(source), "-o", str(binary)], capture_output=True, text=True
    )
    if compiled.returncode != 0:
        result.failures.append(f"compile error:\n{compiled.stderr[-2000:]}")
        return result

    limit = time_limit(problem_dir) * slack
    checker = problem_dir / "checker"
    for case in sorted((problem_dir / "in").glob("*.in")):
        result.total += 1
        answer = problem_dir / "out" / f"{case.stem}.out"
        output = workdir / f"{problem}-{case.stem}.out"
        start = time.perf_counter()
        try:
            with case.open("rb") as fin, output.open("wb") as fout:
                proc = subprocess.run(
                    [str(binary)],
                    stdin=fin,
                    stdout=fout,
                    stderr=subprocess.PIPE,
                    timeout=limit,
                    preexec_fn=unlimited_stack if os.name == "posix" else None,
                )
        except subprocess.TimeoutExpired:
            result.failures.append(f"{case.stem}: TLE (> {limit:.1f} s)")
            continue
        elapsed_ms = (time.perf_counter() - start) * 1000
        result.slowest_ms = max(result.slowest_ms, elapsed_ms)
        if proc.returncode != 0:
            result.failures.append(f"{case.stem}: RE (exit {proc.returncode})")
            continue
        check = subprocess.run(
            [str(checker), str(case), str(output), str(answer)], capture_output=True, text=True
        )
        if check.returncode != 0:
            result.failures.append(f"{case.stem}: WA ({check.stderr.strip()[:200]})")
            continue
        result.passed += 1
        output.unlink()
    return result


def write_summary(results: list[Result]) -> str:
    lines = [
        "| Problem | Template | Tests | Slowest | Result |",
        "| :--- | :--- | ---: | ---: | :--- |",
    ]
    for r in results:
        link = f"[{r.problem}](https://judge.yosupo.jp/problem/{r.problem})"
        status = "pass" if r.ok else "**fail**"
        lines.append(
            f"| {link} | `{r.template}` | {r.passed}/{r.total} | {r.slowest_ms:.0f} ms | {status} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "problems", nargs="*", help="Problem names to run (default: every file in verify/)"
    )
    parser.add_argument("--checker-dir", type=Path, default=DEFAULT_CHECKER_DIR)
    parser.add_argument(
        "--slack",
        type=float,
        default=2.0,
        help="Multiply each problem's time limit by this (CI machines are slower than the judge)",
    )
    args = parser.parse_args()

    files = sorted(VERIFY_DIR.glob("*.test.cpp"))
    if args.problems:
        wanted = set(args.problems)
        files = [f for f in files if parse_header(f)[0] in wanted]
        missing = wanted - {parse_header(f)[0] for f in files}
        if missing:
            raise SystemExit(f"No verify file for: {', '.join(sorted(missing))}")

    ensure_checkout(args.checker_dir)
    results: list[Result] = []
    with tempfile.TemporaryDirectory(prefix="dsa_judge_") as tmp:
        for test_file in files:
            r = verify(test_file, args.checker_dir, Path(tmp), args.slack)
            results.append(r)
            status = "PASS" if r.ok else "FAIL"
            print(
                f"[judge] {r.problem}: {status} {r.passed}/{r.total} (slowest {r.slowest_ms:.0f} ms)",
                flush=True,
            )
            for failure in r.failures[:5]:
                print(f"    {failure}")

    summary = write_summary(results)
    print("\n" + summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write("## Library Checker verification\n\n" + summary)
    return 0 if all(r.ok for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
