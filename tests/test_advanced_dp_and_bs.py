"""Unit and differential tests for Advanced DP and Binary Search on Answer."""

from __future__ import annotations

import itertools
import math
import random

from tests._loader import load_module

dp = load_module("algorithms/dp/advanced_dp.py")
bs = load_module("algorithms/binary-search/advanced_bs.py")


def test_lis_reconstruct_strict_and_non_decreasing() -> None:
    arr = [10, 9, 2, 5, 3, 7, 101, 18]
    seq = dp.lis_reconstruct(arr, strictly_increasing=True)
    assert len(seq) == 4
    assert all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))

    arr2 = [2, 2, 2, 1, 2, 3]
    seq2 = dp.lis_reconstruct(arr2, strictly_increasing=False)
    assert len(seq2) == 5
    assert all(seq2[i] <= seq2[i + 1] for i in range(len(seq2) - 1))


def test_knapsack_variants() -> None:
    assert dp.knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7
    assert dp.knapsack_unbounded([2, 3, 4], [3, 5, 6], 7) == 11  # 2+2+3 -> 3+3+5
    assert dp.knapsack_bounded([2, 3], [3, 5], [1, 2], 8) == 13  # 1*2 + 2*3 = 8 -> 3 + 10


def test_bitmask_tsp_and_elevator_rides() -> None:
    rng = random.Random(13)
    n = 6
    cost = [[0 if i == j else rng.randint(1, 20) for j in range(n)] for i in range(n)]
    brute = min(
        cost[0][perm[0]]
        + sum(cost[perm[i]][perm[i + 1]] for i in range(len(perm) - 1))
        + cost[perm[-1]][0]
        for perm in itertools.permutations(range(1, n))
    )
    assert dp.tsp_min_cost(cost) == brute
    assert dp.min_rides_bitmask([4, 8, 6, 1], 10) == 2
    assert dp.min_rides_bitmask([5, 5, 5, 5], 9) == 4


def test_digit_dp_against_bruteforce() -> None:
    for high in (0, 9, 11, 55, 123, 456):
        brute = sum(
            all(s[i] != s[i + 1] for i in range(len(s) - 1))
            for s in (str(x) for x in range(high + 1))
        )
        assert dp.count_no_adjacent_equal_digits(high) == brute


def test_interval_dp_and_advanced_binary_search() -> None:
    assert dp.matrix_chain_min_cost([10, 30, 5, 60]) == 4500

    assert bs.first_true(0, 100, lambda x: x >= 37) == 37
    assert bs.first_true(0, 10, lambda x: x > 50) == 11
    assert bs.last_true(0, 100, lambda x: x <= 37) == 37
    assert bs.last_true(5, 10, lambda x: x < 0) == 4

    root = bs.real_binary_search(0.0, 10.0, lambda x: x * x >= 3.0)
    assert math.isclose(root, math.sqrt(3.0), rel_tol=1e-12)

    assert bs.ternary_search_int_min(-100, 100, lambda x: (x + 13) ** 2 - 4) == -13
    x_min = bs.ternary_search_real_min(-10.0, 10.0, lambda x: (x - 2.75) ** 2 + 1.0)
    assert math.isclose(x_min, 2.75, abs_tol=1e-7)
