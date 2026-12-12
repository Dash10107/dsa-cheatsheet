"""Unit and randomized tests for algorithms/divide-and-conquer/template.py."""

from __future__ import annotations

import random

from tests._loader import load_module

dc = load_module("algorithms/divide-and-conquer/template.py")


def _brute_force_max_subarray_sum(nums: list[int]) -> int:
    """O(n^2) brute-force oracle for maximum non-empty subarray sum."""
    if not nums:
        return 0
    best = nums[0]
    for i in range(len(nums)):
        running = 0
        for j in range(i, len(nums)):
            running += nums[j]
            if running > best:
                best = running
    return best


# ---------------------------------------------------------------------------
# merge
# ---------------------------------------------------------------------------


def test_merge_empty_and_single_element() -> None:
    assert dc.merge([], []) == []
    assert dc.merge([], [1, 2, 3]) == [1, 2, 3]
    assert dc.merge([1, 2, 3], []) == [1, 2, 3]
    assert dc.merge([1], [2]) == [1, 2]
    assert dc.merge([2], [1]) == [1, 2]
    assert dc.merge([5], [5]) == [5, 5]


def test_merge_overlapping_disjoint_and_duplicates() -> None:
    assert dc.merge([1, 4, 6], [2, 3, 5]) == [1, 2, 3, 4, 5, 6]
    assert dc.merge([1, 2, 3], [4, 5, 6]) == [1, 2, 3, 4, 5, 6]
    assert dc.merge([4, 5, 6], [1, 2, 3]) == [1, 2, 3, 4, 5, 6]
    assert dc.merge([1, 2, 2, 5], [2, 3, 5, 6]) == [1, 2, 2, 2, 3, 5, 5, 6]
    assert dc.merge([-5, -2, 0], [-3, -2, 4]) == [-5, -3, -2, -2, 0, 4]


# ---------------------------------------------------------------------------
# merge_sort and quick_sort
# ---------------------------------------------------------------------------


def test_sorting_edge_cases() -> None:
    cases = [
        [],
        [7],
        [-3],
        [5, 5, 5, 5],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, -1, 0, -5, 3, 0, 2, -1],
        [-4, -2, -9, -2, -1],
    ]
    for arr in cases:
        original = list(arr)
        expected = sorted(arr)
        assert dc.merge_sort(arr) == expected
        assert dc.quick_sort(arr) == expected
        assert arr == original


# ---------------------------------------------------------------------------
# max_subarray_sum
# ---------------------------------------------------------------------------


def test_max_subarray_sum_edge_cases() -> None:
    assert dc.max_subarray_sum([]) == 0
    assert dc.max_subarray_sum([0]) == 0
    assert dc.max_subarray_sum([7]) == 7
    assert dc.max_subarray_sum([-3]) == -3
    assert dc.max_subarray_sum([5, 5, 5, 5]) == 20
    assert dc.max_subarray_sum([-5, -5, -5, -5]) == -5
    assert dc.max_subarray_sum([0, 0, 0, 0]) == 0
    assert dc.max_subarray_sum([1, 2, 3, 4, 5]) == 15
    assert dc.max_subarray_sum([5, 4, 3, 2, 1]) == 15
    assert dc.max_subarray_sum([-5, -2, -8]) == -2
    assert dc.max_subarray_sum([-10, -3, -1, -7]) == -1
    assert dc.max_subarray_sum([-2, 0, -1]) == 0
    assert dc.max_subarray_sum([0, -1, 0, -2, 0]) == 0
    assert dc.max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert dc.max_subarray_sum([2, -1, 2, 3, -9, 4]) == 6


# ---------------------------------------------------------------------------
# Randomized tests
# ---------------------------------------------------------------------------


def test_randomized_against_oracles() -> None:
    rng = random.Random(2026)
    for _ in range(300):
        n = rng.randint(0, 50)
        arr = [rng.randint(-100, 100) for _ in range(n)]
        expected_sorted = sorted(arr)
        expected_max_sub = _brute_force_max_subarray_sum(arr)

        assert dc.merge_sort(arr) == expected_sorted
        assert dc.quick_sort(arr) == expected_sorted
        assert dc.max_subarray_sum(arr) == expected_max_sub
