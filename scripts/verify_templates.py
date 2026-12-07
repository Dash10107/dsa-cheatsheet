#!/usr/bin/env python3
"""Verify Python, C++20, and Java templates across the repository."""

from __future__ import annotations

import argparse
import os
import py_compile
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIRS = ("data-structures", "algorithms", "utils", "cp-kit")
SKIP_RUN_PATTERNS = ("starter", "stress", "fast_io")


def iter_files(suffix: str) -> list[Path]:
    found: list[Path] = []
    for rel in TEMPLATE_DIRS:
        base = ROOT / rel
        if not base.exists():
            continue
        for p in sorted(base.rglob(f"*{suffix}")):
            if ".git" not in p.parts:
                found.append(p)
    return found


def should_run_binary(path: Path) -> bool:
    name = path.name.lower()
    return not any(tok in name for tok in SKIP_RUN_PATTERNS)


def check_python() -> list[str]:
    errors: list[str] = []
    files = iter_files(".py")
    for path in files:
        try:
            py_compile.compile(str(path), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    print(f"[python] checked {len(files)} files ({len(errors)} errors)")
    return errors


def check_cpp(run_binaries: bool) -> list[str]:
    errors: list[str] = []
    files = iter_files(".cpp")
    for path in files:
        rel = path.relative_to(ROOT)
        with tempfile.TemporaryDirectory() as tmpdir:
            binary = Path(tmpdir) / "template_bin"
            cmd = ["g++", "-std=c++20", "-O2", str(path), "-o", str(binary)]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                first_err = res.stderr.strip().splitlines()[:5]
                errors.append(f"{rel}: compile failed\n  " + "\n  ".join(first_err))
                continue
            if run_binaries and should_run_binary(path):
                try:
                    run_res = subprocess.run(
                        [str(binary)],
                        stdin=subprocess.DEVNULL,
                        capture_output=True,
                        text=True,
                        timeout=5,
                    )
                    if run_res.returncode != 0:
                        errors.append(f"{rel}: exited with code {run_res.returncode}")
                except subprocess.TimeoutExpired:
                    errors.append(f"{rel}: timed out after 5s")
    print(f"[cpp] checked {len(files)} files ({len(errors)} errors)")
    return errors


def check_java(run_classes: bool) -> list[str]:
    errors: list[str] = []
    files = iter_files(".java")
    for path in files:
        rel = path.relative_to(ROOT)
        with tempfile.TemporaryDirectory() as tmpdir:
            res = subprocess.run(
                ["javac", "-d", tmpdir, str(path)],
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                first_err = res.stderr.strip().splitlines()[:5]
                errors.append(f"{rel}: compile failed\n  " + "\n  ".join(first_err))
                continue
            if run_classes and should_run_binary(path):
                class_name = path.stem
                if not (Path(tmpdir) / f"{class_name}.class").exists():
                    continue
                try:
                    run_res = subprocess.run(
                        ["java", "-cp", tmpdir, class_name],
                        stdin=subprocess.DEVNULL,
                        capture_output=True,
                        text=True,
                        timeout=5,
                    )
                    if run_res.returncode != 0:
                        errors.append(f"{rel}: exited with code {run_res.returncode}")
                except subprocess.TimeoutExpired:
                    errors.append(f"{rel}: timed out after 5s")
    print(f"[java] checked {len(files)} files ({len(errors)} errors)")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify DSA/CP code templates.")
    parser.add_argument(
        "--lang",
        choices=("all", "python", "cpp", "java"),
        default="all",
        help="Language suite to verify.",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="Execute compiled C++/Java smoke mains (skips interactive CP starters).",
    )
    args = parser.parse_args()

    errors: list[str] = []
    if args.lang in ("all", "python"):
        errors.extend(check_python())
    if args.lang in ("all", "cpp"):
        errors.extend(check_cpp(run_binaries=args.run))
    if args.lang in ("all", "java"):
        errors.extend(check_java(run_classes=args.run))

    if errors:
        print("\nVerification failures:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
