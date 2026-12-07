"""Randomized differential tests for IterativeSegmentTree and LazySegmentTree."""

from __future__ import annotations

import random

from tests._loader import load_module

seg_mod = load_module("data-structures/segment-tree/template.py")


def test_iterative_segtree_non_commutative_monoid() -> None:
    """Verify non-commutative left-to-right merge using linear functions f(x) = a*x + b."""
    mod = 10**9 + 7

    def compose(f: tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:
        # Apply f first, then g: g(f(x)) = g_a * (f_a * x + f_b) + g_b
        fa, fb = f
        ga, gb = g
        return (ga * fa) % mod, (ga * fb + gb) % mod

    rng = random.Random(55)
    n = 30
    funcs = [(rng.randint(1, 50), rng.randint(0, 50)) for _ in range(n)]
    seg = seg_mod.IterativeSegmentTree(funcs, compose, (1, 0))

    for _ in range(200):
        if rng.random() < 0.4:
            idx = rng.randrange(n)
            val = (rng.randint(1, 50), rng.randint(0, 50))
            funcs[idx] = val
            seg.update(idx, val)
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            got_a, got_b = seg.query(l, r)
            x = 7
            cur = x
            for a, b in funcs[l : r + 1]:
                cur = (a * cur + b) % mod
            assert (got_a * x + got_b) % mod == cur


def test_lazy_segtree_add_and_assign_against_bruteforce() -> None:
    rng = random.Random(77)
    n = 40
    arr = [rng.randint(-50, 50) for _ in range(n)]
    lazy = seg_mod.LazySegmentTree(arr)

    for _ in range(400):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        op = rng.randrange(5)
        if op == 0:
            delta = rng.randint(-30, 30)
            lazy.range_add(l, r, delta)
            for i in range(l, r + 1):
                arr[i] += delta
        elif op == 1:
            val = rng.randint(-30, 30)
            lazy.range_assign(l, r, val)
            for i in range(l, r + 1):
                arr[i] = val
        elif op == 2:
            assert lazy.range_sum(l, r) == sum(arr[l : r + 1])
        elif op == 3:
            assert lazy.range_min(l, r) == min(arr[l : r + 1])
        else:
            assert lazy.range_max(l, r) == max(arr[l : r + 1])
