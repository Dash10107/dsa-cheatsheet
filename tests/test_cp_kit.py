"""Unit tests for cp-kit starter helpers and stress tester."""

from __future__ import annotations

import sys
from pathlib import Path

from tests._loader import load_module

starter = load_module("cp-kit/templates/starter_fast_io.py")
stress = load_module("cp-kit/debugging/stress_test.py")


def test_safe_key_bijection() -> None:
    keys = [0, 1, -1, 42, 10**9 + 7]
    mapped = [starter.safe_key(k) for k in keys]
    assert len(set(mapped)) == len(keys)
    # Applying XOR with HASH_SALT twice recovers original key
    assert [starter.safe_key(m) for m in mapped] == keys


def test_bootstrap_deep_recursion() -> None:
    @starter.bootstrap
    def sum_down(n: int):
        if n == 0:
            yield 0
        rest = yield sum_down(n - 1)
        yield n + rest

    # Depth 3000 exceeds default CPython recursion limit (~1000)
    assert sum_down(3000) == 3000 * 3001 // 2


def test_solve_case_tokenizer() -> None:
    tokens = [b"3", b"10", b"20", b"30", b"2", b"5", b"7"]
    ans1, idx = starter.solve_case(tokens, 0)
    ans2, idx = starter.solve_case(tokens, idx)
    assert ans1 == "60"
    assert ans2 == "12"
    assert idx == len(tokens)


def test_stress_tester_pass_and_detect_mismatch(tmp_path: Path) -> None:
    gen = [sys.executable, "-c", "import random; print(random.randint(1, 50))"]
    good = [sys.executable, "-c", "x = int(input()); print(x * 2)"]
    bad = [sys.executable, "-c", "x = int(input()); print(x * 2 + 1)"]

    ok, count = stress.stress_test(gen, good, good, runs=5)
    assert ok is True
    assert count == 5

    fail_file = tmp_path / "failing_case.txt"
    ok2, count2 = stress.stress_test(gen, bad, good, runs=5, save_path=fail_file)
    assert ok2 is False
    assert count2 == 1
    assert fail_file.exists()
    assert fail_file.read_text(encoding="utf-8").strip().isdigit()
