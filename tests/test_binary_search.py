"""Unit and randomized differential tests for the binary search template."""

from __future__ import annotations

import bisect
import math
import random

import pytest

from tests._loader import load_module

bs = load_module("algorithms/binary-search/template.py")


def rotate(arr: list[int], k: int) -> list[int]:
    return arr[k:] + arr[:k]


# ---------------------------------------------------------------- binary_search
def test_binary_search_basic_and_edges() -> None:
    arr = [-7, -3, 0, 4, 9, 15]
    for i, v in enumerate(arr):
        assert bs.binary_search(arr, v) == i
    assert bs.binary_search(arr, 5) == -1
    assert bs.binary_search(arr, -100) == -1
    assert bs.binary_search(arr, 100) == -1
    assert bs.binary_search([], 1) == -1
    assert bs.binary_search([3], 3) == 0
    assert bs.binary_search([3], 2) == -1
    assert bs.binary_search([2, 2, 2], 2) in (0, 1, 2)


# ---------------------------------------------------------------- first / last occurrence
def test_first_and_last_occurrence() -> None:
    arr = [1, 2, 2, 2, 3, 4, 5]
    assert bs.find_first_occurrence(arr, 2) == 1
    assert bs.find_last_occurrence(arr, 2) == 3
    # boundaries
    assert bs.find_first_occurrence(arr, 1) == 0
    assert bs.find_last_occurrence(arr, 5) == 6
    # all equal
    assert bs.find_first_occurrence([7, 7, 7, 7], 7) == 0
    assert bs.find_last_occurrence([7, 7, 7, 7], 7) == 3
    # not found, empty, single element
    assert bs.find_first_occurrence(arr, 6) == -1
    assert bs.find_last_occurrence(arr, 0) == -1
    assert bs.find_first_occurrence([], 1) == -1
    assert bs.find_last_occurrence([], 1) == -1
    assert bs.find_first_occurrence([4], 4) == 0
    assert bs.find_last_occurrence([4], 4) == 0
    assert bs.find_first_occurrence([-5, -5, -1], -5) == 0
    assert bs.find_last_occurrence([-5, -5, -1], -5) == 1


def test_first_and_last_occurrence_random() -> None:
    rng = random.Random(191)
    for _ in range(400):
        arr = sorted(rng.randint(-6, 6) for _ in range(rng.randint(0, 15)))
        target = rng.randint(-8, 8)
        lo = bisect.bisect_left(arr, target)
        hi = bisect.bisect_right(arr, target)
        found = lo < hi
        assert bs.find_first_occurrence(arr, target) == (lo if found else -1)
        assert bs.find_last_occurrence(arr, target) == (hi - 1 if found else -1)
        idx = bs.binary_search(arr, target)
        assert (lo <= idx < hi) if found else idx == -1


# ---------------------------------------------------------------- search_insert_position
def test_search_insert_position() -> None:
    arr = [1, 3, 5, 6]
    assert bs.search_insert_position(arr, 5) == 2
    assert bs.search_insert_position(arr, 2) == 1
    assert bs.search_insert_position(arr, 7) == 4
    assert bs.search_insert_position(arr, 0) == 0
    assert bs.search_insert_position([], 3) == 0
    assert bs.search_insert_position([5], 5) == 0
    assert bs.search_insert_position([5], 1) == 0
    assert bs.search_insert_position([5], 9) == 1
    assert bs.search_insert_position([-4, -2], -3) == 1


def test_search_insert_position_random() -> None:
    rng = random.Random(1910)
    for _ in range(400):
        arr = sorted(rng.sample(range(-30, 30), rng.randint(0, 15)))
        target = rng.randint(-35, 35)
        assert bs.search_insert_position(arr, target) == bisect.bisect_left(arr, target)


# ---------------------------------------------------------------- search_rotated_array
def test_search_rotated_array() -> None:
    arr = [4, 5, 6, 7, 0, 1, 2]
    assert bs.search_rotated_array(arr, 0) == 4
    assert bs.search_rotated_array(arr, 4) == 0
    assert bs.search_rotated_array(arr, 2) == 6
    assert bs.search_rotated_array(arr, 3) == -1
    # unrotated, empty, single element, two elements
    assert bs.search_rotated_array([1, 2, 3, 4, 5], 4) == 3
    assert bs.search_rotated_array([], 1) == -1
    assert bs.search_rotated_array([1], 1) == 0
    assert bs.search_rotated_array([1], 0) == -1
    assert bs.search_rotated_array([3, 1], 1) == 1
    assert bs.search_rotated_array([3, 1], 3) == 0
    assert bs.search_rotated_array([2, 5, -3, -1], -3) == 2
    assert bs.search_rotated_array([2, 5, -3, -1], -2) == -1


def test_search_rotated_array_random() -> None:
    rng = random.Random(19100)
    for _ in range(400):
        base = sorted(rng.sample(range(-40, 40), rng.randint(1, 15)))
        arr = rotate(base, rng.randrange(len(base)))
        target = rng.randint(-45, 45)
        expected = arr.index(target) if target in arr else -1
        assert bs.search_rotated_array(arr, target) == expected


# ---------------------------------------------------------------- find_minimum_rotated
def test_find_minimum_rotated() -> None:
    assert bs.find_minimum_rotated([4, 5, 6, 7, 0, 1, 2]) == 0
    assert bs.find_minimum_rotated([3, 4, 5, 1, 2]) == 1
    assert bs.find_minimum_rotated([1, 2, 3, 4]) == 1  # unrotated
    assert bs.find_minimum_rotated([2, 1]) == 1
    assert bs.find_minimum_rotated([9]) == 9
    assert bs.find_minimum_rotated([-2, 0, -9, -5]) == -9


def test_find_minimum_rotated_empty_raises() -> None:
    with pytest.raises(ValueError):
        bs.find_minimum_rotated([])


def test_find_minimum_rotated_random() -> None:
    rng = random.Random(19101)
    for _ in range(400):
        base = sorted(rng.sample(range(-40, 40), rng.randint(1, 15)))
        arr = rotate(base, rng.randrange(len(base)))
        assert bs.find_minimum_rotated(arr) == min(arr)


# ---------------------------------------------------------------- find_peak_element
def is_peak(arr: list[int], i: int) -> bool:
    left = arr[i - 1] if i > 0 else -math.inf
    right = arr[i + 1] if i + 1 < len(arr) else -math.inf
    return arr[i] >= left and arr[i] >= right


def test_find_peak_element() -> None:
    assert bs.find_peak_element([1, 2, 3, 1]) == 2
    assert bs.find_peak_element([1, 2, 1, 3, 5, 6, 4]) in (1, 5)
    assert bs.find_peak_element([5]) == 0
    assert bs.find_peak_element([1, 2, 3, 4]) == 3  # increasing: last index
    assert bs.find_peak_element([4, 3, 2, 1]) == 0  # decreasing: first index
    assert bs.find_peak_element([-3, -1, -2]) == 1
    assert bs.find_peak_element([]) == -1


def test_find_peak_element_random() -> None:
    rng = random.Random(19102)
    for _ in range(400):
        arr = [rng.randint(-5, 5) for _ in range(rng.randint(1, 15))]
        i = bs.find_peak_element(arr)
        assert 0 <= i < len(arr)
        assert is_peak(arr, i)


# ---------------------------------------------------------------- search_2d_matrix
def test_search_2d_matrix() -> None:
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    for row in matrix:
        for v in row:
            assert bs.search_2d_matrix(matrix, v) is True
    for v in (0, 2, 13, 21, 61):
        assert bs.search_2d_matrix(matrix, v) is False
    assert bs.search_2d_matrix([], 1) is False
    assert bs.search_2d_matrix([[]], 1) is False
    assert bs.search_2d_matrix([[5]], 5) is True
    assert bs.search_2d_matrix([[5]], 4) is False
    assert bs.search_2d_matrix([[1, 2, 3]], 3) is True  # single row
    assert bs.search_2d_matrix([[1], [2], [3]], 1) is True  # single column
    assert bs.search_2d_matrix([[-9, -4], [-1, 0]], -4) is True


def test_search_2d_matrix_random() -> None:
    rng = random.Random(19103)
    for _ in range(300):
        rows, cols = rng.randint(1, 5), rng.randint(1, 5)
        flat = sorted(rng.sample(range(-50, 50), rows * cols))
        matrix = [flat[r * cols : (r + 1) * cols] for r in range(rows)]
        target = rng.randint(-55, 55)
        assert bs.search_2d_matrix(matrix, target) is (target in flat)


# ---------------------------------------------------------------- sqrt_binary_search
def test_sqrt_binary_search() -> None:
    assert bs.sqrt_binary_search(0) == 0
    assert bs.sqrt_binary_search(1) == 1
    assert bs.sqrt_binary_search(2) == 1
    assert bs.sqrt_binary_search(3) == 1
    assert bs.sqrt_binary_search(4) == 2
    assert bs.sqrt_binary_search(8) == 2
    assert bs.sqrt_binary_search(9) == 3
    assert bs.sqrt_binary_search(2**31 - 1) == 46340
    big = 10**40 + 12345
    assert bs.sqrt_binary_search(big) == math.isqrt(big)
    assert bs.sqrt_binary_search((10**20) ** 2) == 10**20


def test_sqrt_binary_search_negative_raises() -> None:
    with pytest.raises(ValueError):
        bs.sqrt_binary_search(-1)


def test_sqrt_binary_search_random() -> None:
    rng = random.Random(19104)
    for x in range(0, 300):
        assert bs.sqrt_binary_search(x) == math.isqrt(x)
    for _ in range(300):
        x = rng.randint(0, 10**18)
        assert bs.sqrt_binary_search(x) == math.isqrt(x)
