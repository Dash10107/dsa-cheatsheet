"""Unit tests for the DP framework template in algorithms/dp/framework.py."""

from __future__ import annotations

import pytest

from tests._loader import load_module

dp_framework = load_module("algorithms/dp/framework.py")


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (-5, 0),
        (-1, 0),
        (0, 0),
        (1, 1),
        (2, 1),
        (10, 55),
        (20, 6765),
        (35, 9227465),
    ],
)
def test_fibonacci(n: int, expected: int) -> None:
    assert dp_framework.fibonacci(n) == expected


def test_coin_change_base_and_edge_cases() -> None:
    assert dp_framework.coin_change([1, 2, 5], 0) == 0
    assert dp_framework.coin_change([], 0) == 0
    assert dp_framework.coin_change([], 5) == -1
    assert dp_framework.coin_change([1, 2, 5], -1) == -1
    assert dp_framework.coin_change([2, 5], -10) == -1
    assert dp_framework.coin_change([0], 3) == -1
    assert dp_framework.coin_change([0, -2, 1, 2], 3) == 2


def test_coin_change_single_and_impossible() -> None:
    assert dp_framework.coin_change([5], 15) == 3
    assert dp_framework.coin_change([5], 7) == -1
    assert dp_framework.coin_change([2], 3) == -1
    assert dp_framework.coin_change([5, 10], 3) == -1


@pytest.mark.parametrize(
    ("coins", "amount", "expected"),
    [
        ([1, 3, 4], 6, 2),
        ([1, 5, 6, 9], 11, 2),
        ([1, 4, 5], 8, 2),
        ([1, 2, 5], 11, 3),
    ],
)
def test_coin_change_greedy_traps(coins: list[int], amount: int, expected: int) -> None:
    assert dp_framework.coin_change(coins, amount) == expected


def test_knapsack_01_edge_cases() -> None:
    assert dp_framework.knapsack_01([], [], 0) == 0
    assert dp_framework.knapsack_01([], [], 10) == 0
    assert dp_framework.knapsack_01([1, 2, 3], [10, 20, 30], 0) == 0
    assert dp_framework.knapsack_01([1, 2, 3], [10, 20, 30], -1) == 0
    assert dp_framework.knapsack_01([], [], -5) == 0

    with pytest.raises(ValueError, match="same length"):
        dp_framework.knapsack_01([1, 2], [10], 5)


def test_knapsack_01_single_and_all_heavy() -> None:
    assert dp_framework.knapsack_01([3], [10], 5) == 10
    assert dp_framework.knapsack_01([5], [10], 5) == 10
    assert dp_framework.knapsack_01([6], [10], 5) == 0
    assert dp_framework.knapsack_01([6, 7, 8], [10, 20, 30], 5) == 0


def test_knapsack_01_greedy_trap() -> None:
    # Greedy by value/weight takes 10 (60) + 20 (100) = 160; optimal is 20 + 30 = 220.
    assert dp_framework.knapsack_01([10, 20, 30], [60, 100, 120], 50) == 220
    # Greedy by value/weight takes 5 (7) + 1 (1) = 8; optimal is 3 + 4 = 9.
    assert dp_framework.knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
