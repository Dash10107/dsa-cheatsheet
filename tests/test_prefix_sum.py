"""Unit and randomized brute-force tests for the prefix sum template."""

from __future__ import annotations

import random

import pytest

from tests._loader import load_module

mod = load_module("algorithms/prefix-sum/template.py")


def test_build_prefix_sum_1d() -> None:
    assert mod.build_prefix_sum_1d([]) == [0]
    assert mod.build_prefix_sum_1d([5]) == [0, 5]
    assert mod.build_prefix_sum_1d([1, 2, 3, 4]) == [0, 1, 3, 6, 10]
    assert mod.build_prefix_sum_1d([2, -1, 3, -4]) == [0, 2, 1, 4, 0]


def test_range_sum_1d_random() -> None:
    rng = random.Random(51)
    for _ in range(200):
        arr = [rng.randint(-20, 20) for _ in range(rng.randint(1, 15))]
        prefix = mod.build_prefix_sum_1d(arr)
        for left in range(len(arr)):
            for right in range(left, len(arr)):
                assert mod.range_sum_1d(prefix, left, right) == sum(
                    arr[left : right + 1]
                )


@pytest.mark.parametrize("matrix", [[], [[]], [[], []]])
def test_range_sum_2d_rejects_queries_without_cells(matrix: list[list[int]]) -> None:
    prefix = mod.build_prefix_sum_2d(matrix)
    assert prefix == []
    with pytest.raises(ValueError, match="empty matrix"):
        mod.range_sum_2d(prefix, 0, 0, 0, 0)


def test_range_sum_2d() -> None:
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    prefix = mod.build_prefix_sum_2d(matrix)
    assert prefix[0] == [0, 0, 0, 0]
    assert mod.range_sum_2d(prefix, 0, 0, 2, 2) == 45
    assert mod.range_sum_2d(prefix, 1, 1, 2, 2) == 28
    assert mod.range_sum_2d(prefix, 0, 2, 1, 2) == 9
    assert mod.range_sum_2d(mod.build_prefix_sum_2d([[42]]), 0, 0, 0, 0) == 42


def test_range_sum_2d_random() -> None:
    rng = random.Random(52)
    for _ in range(100):
        rows, cols = rng.randint(1, 5), rng.randint(1, 5)
        matrix = [[rng.randint(-9, 9) for _ in range(cols)] for _ in range(rows)]
        prefix = mod.build_prefix_sum_2d(matrix)
        for r1 in range(rows):
            for r2 in range(r1, rows):
                for c1 in range(cols):
                    for c2 in range(c1, cols):
                        expected = sum(
                            matrix[r][c]
                            for r in range(r1, r2 + 1)
                            for c in range(c1, c2 + 1)
                        )
                        assert mod.range_sum_2d(prefix, r1, c1, r2, c2) == expected


def test_subarray_sum_equals_k() -> None:
    assert mod.subarray_sum_equals_k([], 0) == 0
    assert mod.subarray_sum_equals_k([1, 1, 1], 2) == 2
    assert mod.subarray_sum_equals_k([1, 2, 3], 3) == 2
    assert mod.subarray_sum_equals_k([1, -1, 0], 0) == 3
    assert mod.subarray_sum_equals_k([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4


def test_subarray_sum_equals_k_random() -> None:
    rng = random.Random(53)
    for _ in range(200):
        arr = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]
        k = rng.randint(-5, 10)
        expected = sum(
            sum(arr[i:j]) == k
            for i in range(len(arr))
            for j in range(i + 1, len(arr) + 1)
        )
        assert mod.subarray_sum_equals_k(arr, k) == expected


def test_find_pivot_index() -> None:
    assert mod.find_pivot_index([]) == -1
    assert mod.find_pivot_index([1]) == 0
    assert mod.find_pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert mod.find_pivot_index([1, 2, 3]) == -1
    assert mod.find_pivot_index([2, 1, -1]) == 0


def test_product_except_self() -> None:
    assert mod.product_except_self([]) == []
    assert mod.product_except_self([5]) == [1]
    assert mod.product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert mod.product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_continuous_subarray_sum() -> None:
    assert mod.continuous_subarray_sum([], 6) is False
    assert mod.continuous_subarray_sum([23, 2, 4, 6, 7], 6) is True
    assert mod.continuous_subarray_sum([23, 2, 6, 4, 7], 6) is True
    assert mod.continuous_subarray_sum([23, 2, 6, 4, 7], 13) is False
    assert mod.continuous_subarray_sum([5], 5) is False


def test_max_subarray_sum_circular() -> None:
    assert mod.max_subarray_sum_circular([1, -2, 3, -2]) == 3
    assert mod.max_subarray_sum_circular([5, -3, 5]) == 10
    assert mod.max_subarray_sum_circular([-3, -2, -3]) == -2
    assert mod.max_subarray_sum_circular([7]) == 7


@pytest.mark.parametrize("nums", [[], [4, -4]])
def test_divisible_subarrays_reject_zero(nums: list[int]) -> None:
    with pytest.raises(ValueError, match="nonzero"):
        mod.subarrays_div_by_k(nums, 0)


@pytest.mark.parametrize(("divisor", "expected"), [(5, 7), (-5, 7), (1, 21)])
def test_divisible_subarrays(divisor: int, expected: int) -> None:
    assert mod.subarrays_div_by_k([4, 5, 0, -2, -3, 1], divisor) == expected
    assert mod.subarrays_div_by_k([], divisor) == 0


@pytest.mark.parametrize(("nums", "k"), [([2000000000, 2000000000], 3), ([2], 2147483647)])
def test_divisible_subarrays_no_overflow(nums: list[int], k: int) -> None:
    assert mod.subarrays_div_by_k(nums, k) == 0
