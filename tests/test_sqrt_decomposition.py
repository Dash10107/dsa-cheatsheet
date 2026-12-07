"""Randomized differential tests for SqrtBlockArray, Step-Size Bucketing, and Mo's Algorithm."""

from __future__ import annotations

import random

from tests._loader import load_module

sq_mod = load_module("algorithms/sqrt-decomposition/template.py")


def test_sqrt_block_array_against_bruteforce() -> None:
    rng = random.Random(41)
    n = 55
    arr = [rng.randint(-20, 20) for _ in range(n)]
    sq = sq_mod.SqrtBlockArray(arr)

    for _ in range(300):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        if rng.random() < 0.5:
            delta = rng.randint(-15, 15)
            sq.range_add(l, r, delta)
            for i in range(l, r + 1):
                arr[i] += delta
        else:
            assert sq.range_sum(l, r) == sum(arr[l : r + 1])


def test_strided_range_mul_against_bruteforce() -> None:
    rng = random.Random(52)
    mod = 10**9 + 7
    n = 60
    nums = [rng.randint(1, 100) for _ in range(n)]
    queries = []
    expected = list(nums)

    for _ in range(120):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        k = rng.randint(1, 15)
        v = rng.randint(1, 1000)
        queries.append((l, r, k, v))
        for i in range(l, r + 1, k):
            expected[i] = (expected[i] * v) % mod

    assert sq_mod.apply_strided_range_mul(nums, queries, mod) == expected


def test_mo_distinct_count_against_bruteforce() -> None:
    rng = random.Random(63)
    n = 60
    arr = [rng.randint(-10, 10) for _ in range(n)]
    queries = [(l, rng.randrange(l, n)) for l in (rng.randrange(n) for _ in range(150))]

    got = sq_mod.mo_distinct_count(arr, queries)
    expected = [len(set(arr[l : r + 1])) for l, r in queries]
    assert got == expected
