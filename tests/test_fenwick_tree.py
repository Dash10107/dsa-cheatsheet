"""Randomized differential tests for FenwickTree, RangeFenwick, and XorFenwick."""

from __future__ import annotations

import random

from tests._loader import load_module

bit_mod = load_module("data-structures/fenwick-tree/template.py")


def test_fenwick_point_and_lower_bound() -> None:
    rng = random.Random(101)
    n = 40
    arr = [rng.randint(0, 5) for _ in range(n)]
    bit = bit_mod.FenwickTree.from_array(arr)

    for _ in range(250):
        if rng.random() < 0.4:
            idx = rng.randrange(n)
            delta = rng.randint(0, 4)
            arr[idx] += delta
            bit.add(idx, delta)
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            assert bit.range_sum(l, r) == sum(arr[l : r + 1])

            total = sum(arr)
            target = rng.randint(0, total + 3)
            got = bit.lower_bound(target)
            # Brute-force lower bound
            acc = 0
            expected = n
            if target <= 0:
                expected = 0
            else:
                for i, v in enumerate(arr):
                    acc += v
                    if acc >= target:
                        expected = i
                        break
            assert got == expected


def test_range_fenwick_against_bruteforce() -> None:
    rng = random.Random(202)
    n = 50
    arr = [0] * n
    rbit = bit_mod.RangeFenwick(n)

    for _ in range(300):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        if rng.random() < 0.5:
            val = rng.randint(-100, 100)
            rbit.range_add(l, r, val)
            for i in range(l, r + 1):
                arr[i] += val
        else:
            assert rbit.range_sum(l, r) == sum(arr[l : r + 1])


def test_xor_fenwick_range_updates() -> None:
    rng = random.Random(303)
    n = 45
    arr = [0] * n
    xbit = bit_mod.XorFenwick(n)

    for _ in range(250):
        if rng.random() < 0.5:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            val = rng.randint(0, 10_000)
            xbit.range_xor(l, r, val)
            for i in range(l, r + 1):
                arr[i] ^= val
        else:
            idx = rng.randrange(n)
            assert xbit.prefix_xor(idx) == arr[idx]
