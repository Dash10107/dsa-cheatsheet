#!/usr/bin/env python3
"""
Automated competitive programming stress tester.

Repeatedly runs a generator command and compares stdout of an optimized solution
against a brute-force reference implementation. Stops on the first counterexample
and saves the failing input to disk.
"""

from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str], stdin_data: str = "", timeout: float = 5.0) -> tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        input=stdin_data,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return proc.returncode, proc.stdout, proc.stderr


def normalize_output(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip().splitlines())


def stress_test(
    gen_cmd: list[str],
    sol_cmd: list[str],
    brute_cmd: list[str],
    runs: int = 200,
    timeout: float = 5.0,
    save_path: Path | None = None,
) -> tuple[bool, int]:
    """
    Run `runs` randomized differential tests.

    Returns (all_passed, executed_count).
    """
    for case_idx in range(1, runs + 1):
        role = "generator"
        try:
            g_rc, test_input, g_err = run_cmd(gen_cmd, timeout=timeout)
            if g_rc != 0:
                print(f"[case {case_idx}] generator failed (rc={g_rc}): {g_err}", file=sys.stderr)
                return False, case_idx

            role = "brute"
            b_rc, expected, b_err = run_cmd(brute_cmd, stdin_data=test_input, timeout=timeout)
            if b_rc != 0:
                print(f"[case {case_idx}] brute failed (rc={b_rc}): {b_err}", file=sys.stderr)
                return False, case_idx

            role = "solution"
            s_rc, actual, s_err = run_cmd(sol_cmd, stdin_data=test_input, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            if role == "solution" and save_path is not None:
                try:
                    save_path.write_text(test_input, encoding="utf-8")
                except OSError as save_error:
                    print(f"Could not save failing input to {save_path}: {save_error}", file=sys.stderr)
            print(f"[case {case_idx}] {role} timed out after {timeout}s", file=sys.stderr)
            for label, output in (("stdout", exc.stdout), ("stderr", exc.stderr)):
                if output:
                    # Partial output can be bytes even with text=True.
                    if isinstance(output, bytes):
                        output = output.decode(errors="replace")
                    print(f"--- {label} ---\n{output.rstrip()}", file=sys.stderr)
            return False, case_idx

        if s_rc != 0 or normalize_output(actual) != normalize_output(expected):
            if save_path is not None:
                save_path.write_text(test_input, encoding="utf-8")
            print(f"Mismatch on case #{case_idx} (sol rc={s_rc})")
            if s_err:
                print(f"--- stderr ---\n{s_err.strip()}")
            print(f"--- input ---\n{test_input.strip()}")
            print(f"--- expected ---\n{expected.strip()}")
            print(f"--- actual ---\n{actual.strip()}")
            return False, case_idx

    return True, runs


def main() -> int:
    parser = argparse.ArgumentParser(description="Differential stress tester for CP solutions.")
    parser.add_argument("--gen", required=True, help="Generator command, e.g. 'python3 gen.py'")
    parser.add_argument("--sol", required=True, help="Optimized solution command")
    parser.add_argument("--brute", required=True, help="Brute-force reference command")
    parser.add_argument("--runs", type=int, default=200, help="Number of random test cases")
    parser.add_argument("--timeout", type=float, default=5.0, help="Per-process timeout in seconds")
    parser.add_argument(
        "--save",
        type=Path,
        default=Path("failing_case.txt"),
        help="File to store the first counterexample input",
    )
    args = parser.parse_args()

    ok, count = stress_test(
        gen_cmd=shlex.split(args.gen),
        sol_cmd=shlex.split(args.sol),
        brute_cmd=shlex.split(args.brute),
        runs=args.runs,
        timeout=args.timeout,
        save_path=args.save,
    )
    if ok:
        print(f"All {count} randomized cases passed.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
