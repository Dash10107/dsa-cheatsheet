"""Unit and randomized tests for data-structures/arrays/implementation.py."""

from __future__ import annotations

import random

import pytest

from tests._loader import load_module

arr_mod = load_module("data-structures/arrays/implementation.py")
DynamicArray = arr_mod.DynamicArray


# ---------------------------------------------------------------------------
# DynamicArray
# ---------------------------------------------------------------------------


def test_dynamic_array_init_and_empty_state() -> None:
    arr = DynamicArray()
    assert len(arr) == 0
    assert arr.capacity == 2
    assert str(arr) == "[]"

    custom = DynamicArray(capacity=5)
    assert len(custom) == 0
    assert custom.capacity == 5
    assert str(custom) == "[]"

    for bad_cap in (0, -1, -10):
        with pytest.raises(ValueError):
            DynamicArray(capacity=bad_cap)


def test_dynamic_array_append_and_resizing() -> None:
    arr = DynamicArray(capacity=2)
    arr.append(10)
    assert len(arr) == 1
    assert arr.capacity == 2

    arr.append(20)
    assert len(arr) == 2
    assert arr.capacity == 2

    # Triggers first resize: 2 -> 4
    arr.append(30)
    assert len(arr) == 3
    assert arr.capacity == 4

    arr.append(40)
    assert arr.capacity == 4

    # Triggers second resize: 4 -> 8
    arr.append(50)
    assert len(arr) == 5
    assert arr.capacity == 8

    # Triggers third resize: 8 -> 16
    for v in range(60, 100, 10):
        arr.append(v)
    assert len(arr) == 9
    assert arr.capacity == 16
    assert [arr[i] for i in range(len(arr))] == [10, 20, 30, 40, 50, 60, 70, 80, 90]
    assert str(arr) == "[10, 20, 30, 40, 50, 60, 70, 80, 90]"


def test_dynamic_array_indexing_and_bounds() -> None:
    arr = DynamicArray()
    with pytest.raises(IndexError):
        _ = arr[0]
    with pytest.raises(IndexError):
        arr[0] = 1
    with pytest.raises(IndexError):
        _ = arr[-1]

    arr.append("a")
    assert arr[0] == "a"
    assert str(arr) == "['a']"

    arr.append("b")
    arr.append("c")
    arr[0] = "x"
    arr[1] = "y"
    arr[2] = "z"
    assert [arr[i] for i in range(3)] == ["x", "y", "z"]

    for bad_idx in (-1, -5, 3, 4):
        with pytest.raises(IndexError):
            _ = arr[bad_idx]
        with pytest.raises(IndexError):
            arr[bad_idx] = "bad"


def test_dynamic_array_insert() -> None:
    arr = DynamicArray(capacity=1)

    # Insert at index 0 into empty array
    arr.insert(0, 20)
    assert [arr[i] for i in range(len(arr))] == [20]
    assert arr.capacity == 1

    # Insert at front, triggering resize (1 -> 2)
    arr.insert(0, 10)
    assert [arr[i] for i in range(len(arr))] == [10, 20]
    assert arr.capacity == 2

    # Insert at end (index == len), triggering resize (2 -> 4)
    arr.insert(len(arr), 40)
    assert [arr[i] for i in range(len(arr))] == [10, 20, 40]
    assert arr.capacity == 4

    # Insert in middle
    arr.insert(2, 30)
    assert [arr[i] for i in range(len(arr))] == [10, 20, 30, 40]
    assert len(arr) == 4

    for bad_idx in (-1, len(arr) + 1):
        with pytest.raises(IndexError):
            arr.insert(bad_idx, 99)


def test_dynamic_array_delete_and_stale_slot_cleanup() -> None:
    arr = DynamicArray(capacity=4)
    with pytest.raises(IndexError):
        arr.delete(0)

    for v in [10, 20, 30, 40, 50]:
        arr.append(v)

    # Delete middle element
    arr.delete(2)
    assert [arr[i] for i in range(len(arr))] == [10, 20, 40, 50]
    assert arr.data[len(arr)] is None

    # Delete first element
    arr.delete(0)
    assert [arr[i] for i in range(len(arr))] == [20, 40, 50]
    assert arr.data[len(arr)] is None

    # Delete last element
    arr.delete(len(arr) - 1)
    assert [arr[i] for i in range(len(arr))] == [20, 40]
    assert arr.data[len(arr)] is None

    # Delete remaining elements down to empty
    arr.delete(1)
    arr.delete(0)
    assert len(arr) == 0
    assert str(arr) == "[]"
    assert all(slot is None for slot in arr.data)

    for bad_idx in (-1, 0, 1):
        with pytest.raises(IndexError):
            arr.delete(bad_idx)


def test_dynamic_array_randomized_against_list() -> None:
    rng = random.Random(42)
    arr = DynamicArray(capacity=1)
    ref: list[int] = []

    for step in range(200):
        op = rng.choice(["append", "insert", "delete", "set"])
        if op == "append" or not ref:
            arr.append(step)
            ref.append(step)
        elif op == "insert":
            idx = rng.randint(0, len(ref))
            arr.insert(idx, step)
            ref.insert(idx, step)
        elif op == "delete":
            idx = rng.randrange(len(ref))
            arr.delete(idx)
            ref.pop(idx)
        else:
            idx = rng.randrange(len(ref))
            arr[idx] = step
            ref[idx] = step

        assert len(arr) == len(ref)
        assert [arr[i] for i in range(len(arr))] == ref
        assert str(arr) == str(ref)


# ---------------------------------------------------------------------------
# Array algorithms
# ---------------------------------------------------------------------------


def test_reverse_array() -> None:
    empty: list[int] = []
    arr_mod.reverse_array(empty)
    assert empty == []

    single = [42]
    arr_mod.reverse_array(single)
    assert single == [42]

    even = [1, 2, 3, 4]
    arr_mod.reverse_array(even)
    assert even == [4, 3, 2, 1]

    odd = [1, 2, 3, 4, 5]
    arr_mod.reverse_array(odd)
    assert odd == [5, 4, 3, 2, 1]


def test_rotate_array() -> None:
    empty: list[int] = []
    arr_mod.rotate_array(empty, 3)
    assert empty == []

    single = [7]
    arr_mod.rotate_array(single, 5)
    assert single == [7]

    nums = [1, 2, 3, 4, 5, 6, 7]
    arr_mod.rotate_array(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]

    # k == 0, k == n, k > n, negative k
    base = [10, 20, 30, 40]
    for k, expected in [
        (0, [10, 20, 30, 40]),
        (4, [10, 20, 30, 40]),
        (6, [30, 40, 10, 20]),
        (-1, [20, 30, 40, 10]),
    ]:
        data = list(base)
        arr_mod.rotate_array(data, k)
        assert data == expected


def test_find_peak_element() -> None:
    assert arr_mod.find_peak_element([5]) == 0
    assert arr_mod.find_peak_element([1, 2, 3, 4]) == 3
    assert arr_mod.find_peak_element([4, 3, 2, 1]) == 0

    for nums in ([1, 2, 3, 1], [1, 2, 1, 3, 5, 6, 4]):
        idx = arr_mod.find_peak_element(nums)
        assert 0 <= idx < len(nums)
        left_ok = idx == 0 or nums[idx] > nums[idx - 1]
        right_ok = idx == len(nums) - 1 or nums[idx] > nums[idx + 1]
        assert left_ok and right_ok


def test_product_except_self() -> None:
    assert arr_mod.product_except_self([]) == []
    assert arr_mod.product_except_self([5]) == [1]
    assert arr_mod.product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert arr_mod.product_except_self([1, 0, 3, 4]) == [0, 12, 0, 0]
    assert arr_mod.product_except_self([0, 0, 3]) == [0, 0, 0]
    assert arr_mod.product_except_self([-1, 2, -3, 4]) == [-24, 12, -8, 6]


def test_spiral_matrix() -> None:
    assert arr_mod.spiral_matrix([]) == []
    assert arr_mod.spiral_matrix([[]]) == []
    assert arr_mod.spiral_matrix([[9]]) == [9]
    assert arr_mod.spiral_matrix([[1, 2, 3, 4]]) == [1, 2, 3, 4]
    assert arr_mod.spiral_matrix([[1], [2], [3]]) == [1, 2, 3]
    assert arr_mod.spiral_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [
        1,
        2,
        3,
        6,
        9,
        8,
        7,
        4,
        5,
    ]
    assert arr_mod.spiral_matrix([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
        1,
        2,
        3,
        4,
        8,
        12,
        11,
        10,
        9,
        5,
        6,
        7,
    ]


def test_merge_intervals() -> None:
    assert arr_mod.merge_intervals([]) == []
    assert arr_mod.merge_intervals([[1, 5]]) == [[1, 5]]
    assert arr_mod.merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6],
        [8, 10],
        [15, 18],
    ]
    assert arr_mod.merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert arr_mod.merge_intervals([[5, 7], [1, 10], [2, 3]]) == [[1, 10]]


def test_find_duplicate() -> None:
    assert arr_mod.find_duplicate([1, 1]) == 1
    assert arr_mod.find_duplicate([1, 3, 4, 2, 2]) == 2
    assert arr_mod.find_duplicate([3, 1, 3, 4, 2]) == 3
    assert arr_mod.find_duplicate([2, 2, 2, 2, 2]) == 2


def test_max_subarray_sum() -> None:
    assert arr_mod.max_subarray_sum([-3]) == -3
    assert arr_mod.max_subarray_sum([-5, -2, -8]) == -2
    assert arr_mod.max_subarray_sum([1, 2, 3, 4]) == 10
    assert arr_mod.max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_two_sum() -> None:
    assert arr_mod.two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert arr_mod.two_sum([3, 3], 6) == [0, 1]
    assert arr_mod.two_sum([-3, 4, 3, 90], 0) == [0, 2]
    assert arr_mod.two_sum([1, 2, 3], 10) == []


def test_three_sum() -> None:
    assert arr_mod.three_sum([]) == []
    assert arr_mod.three_sum([1, -1]) == []
    assert arr_mod.three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert arr_mod.three_sum([1, 2, 3, 4]) == []
    assert arr_mod.three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
