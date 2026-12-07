"""Randomized differential tests for WeightedDSU, RollbackDSU, and Advanced Sliding Window."""

from __future__ import annotations

import random

from tests._loader import load_module

dsu = load_module("data-structures/disjoint-set/advanced_dsu.py")
win = load_module("algorithms/sliding-window/advanced_window.py")


def test_weighted_dsu_against_true_potentials() -> None:
    rng = random.Random(88)
    n = 25
    truth = [rng.randint(-50, 50) for _ in range(n)]
    wd = dsu.WeightedDSU(n)

    for _ in range(60):
        u, v = rng.randrange(n), rng.randrange(n)
        assert wd.unite(u, v, truth[v] - truth[u]) is True
        assert wd.diff(u, v) == truth[v] - truth[u]

    # Contradictory assertion on an already connected pair must return False
    u, v = 0, 1
    wd.unite(u, v, truth[v] - truth[u])
    assert wd.unite(u, v, truth[v] - truth[u] + 1) is False


def test_rollback_dsu_nested_snapshots() -> None:
    rd = dsu.RollbackDSU(6)
    rd.union(0, 1)
    s1 = rd.snapshot()
    rd.union(2, 3)
    rd.union(1, 2)
    assert rd.components == 3 and rd.find(0) == rd.find(3)

    s2 = rd.snapshot()
    rd.union(4, 5)
    rd.union(3, 4)
    assert rd.components == 1

    rd.rollback(s2)
    assert rd.components == 3 and rd.find(0) == rd.find(3) and rd.find(0) != rd.find(4)

    rd.rollback(s1)
    assert rd.components == 5 and rd.find(0) == rd.find(1) and rd.find(1) != rd.find(2)


def test_sliding_window_median_cost_and_mex_against_bruteforce() -> None:
    rng = random.Random(99)
    for k in (1, 2, 3, 4, 7):
        arr = [rng.randint(-10, 10) for _ in range(40)]
        meds, costs = win.sliding_window_median_and_cost(arr, k)
        for i in range(len(arr) - k + 1):
            sub = sorted(arr[i : i + k])
            expected_med = sub[(k - 1) // 2]
            expected_cost = sum(abs(x - expected_med) for x in sub)
            assert meds[i] == expected_med
            assert costs[i] == expected_cost

        arr_nonneg = [rng.randint(0, k + 2) for _ in range(40)]
        got_mex = win.sliding_window_mex(arr_nonneg, k)
        for i in range(len(arr_nonneg) - k + 1):
            s = set(arr_nonneg[i : i + k])
            expected_mex = next(v for v in range(k + 2) if v not in s)
            assert got_mex[i] == expected_mex
