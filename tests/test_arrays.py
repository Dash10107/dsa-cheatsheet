"""
unit and random tests for this array module
"""

from __future__ import annotations

import random
from itertools import combinations
from math import prod

import pytest

from tests._loader import load_module

mod = load_module("data-structures/arrays/template.py")


# helper for two_sum


def brute_two_sum(nums: list[int], target: int) -> list[int]:
    for i, j in combinations(range(len(nums)), 2):
        if nums[i] + nums[j] == target:
            return [i, j]

    return []


# helper for max_subarray


def brute_max_subarray(nums: list[int]) -> float | int:
    if not nums:
        return float("-inf")

    return max(sum(nums[i:j]) for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))


# hlpr for product_except


def brute_product_except_self(nums: list[int]) -> list[int]:
    return [prod(nums[:i] + nums[i + 1 :]) for i in range(len(nums))]


def test_array_initialization() -> None:
    arr = mod.Array()

    assert arr.data == []
    assert arr.size() == 0


def test_array_initialization_with_values() -> None:
    arr = mod.Array([10, 20, 30])

    assert arr.data == [10, 20, 30]
    assert arr.size() == 3


def test_array_get_and_set() -> None:
    arr = mod.Array([10, 20, 30])

    # Test get
    assert arr.get(0) == 10
    assert arr.get(1) == 20
    assert arr.get(2) == 30

    # Test set
    arr.set(1, 99)

    assert arr.get(1) == 99
    assert arr.data == [10, 99, 30]


def test_array_invalid_indices() -> None:
    arr = mod.Array([10, 20, 30])

    # Negative and out-of-range indices
    assert arr.get(-1) is None
    assert arr.get(3) is None

    # Invalid set should not modify the array
    arr.set(-1, 100)
    arr.set(3, 100)

    assert arr.data == [10, 20, 30]


# Append into array test-case


def test_array_append() -> None:
    arr = mod.Array()

    arr.append(10)
    assert arr.data == [10]

    arr.append(20)
    assert arr.data == [10, 20]

    arr.append(30)
    assert arr.data == [10, 20, 30]

    assert arr.size() == 3


# insert into array test-case


def test_array_insert() -> None:
    arr = mod.Array([10, 30])

    arr.insert(1, 20)
    assert arr.data == [10, 20, 30]

    arr.insert(0, 5)
    assert arr.data == [5, 10, 20, 30]

    arr.insert(arr.size(), 40)
    assert arr.data == [5, 10, 20, 30, 40]

    assert arr.size() == 5


# remove & pop function tests


def test_array_remove() -> None:
    arr = mod.Array([10, 20, 30, 20])

    # Remove an existing value
    arr.remove(20)
    assert arr.data == [10, 30, 20]

    # Remove a value that does not exist
    arr.remove(99)
    assert arr.data == [10, 30, 20]

    # Remove the remaining duplicate
    arr.remove(20)
    assert arr.data == [10, 30]

    assert arr.size() == 2


def test_array_pop() -> None:
    arr = mod.Array([10, 20, 30])

    assert arr.pop() == 30
    assert arr.data == [10, 20]

    # Pop using an explicit index
    assert arr.pop(0) == 10
    assert arr.data == [20]

    assert arr.size() == 1


# edge case pop()
def test_array_pop_empty() -> None:
    arr = mod.Array()

    with pytest.raises(IndexError):
        arr.pop()


# size and initialize __str__()


def test_array_size() -> None:
    arr = mod.Array()

    assert arr.size() == 0

    arr.append(10)
    assert arr.size() == 1

    arr.append(20)
    assert arr.size() == 2

    arr.pop()
    assert arr.size() == 1


def test_array_string_representation() -> None:
    assert str(mod.Array()) == "[]"
    assert str(mod.Array([1, 2, 3])) == "[1, 2, 3]"


# two_sum test-cases


def test_two_sum() -> None:
    assert mod.two_sum([2, 7, 11, 15], 9) == [0, 1]

    assert mod.two_sum([3, 2, 4], 6) == [1, 2]

    assert mod.two_sum([3, 3], 6) == [0, 1]

    # Negative numbers
    assert mod.two_sum([-3, 4, 2, 5], 1) == [0, 1]

    # Edge cases
    assert mod.two_sum([], 0) == []
    assert mod.two_sum([5], 10) == []
    assert mod.two_sum([1, 2, 3], 100) == []


# randomized test for two_sum


def test_two_sum_random() -> None:
    rng = random.Random(74)

    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(0, 15))]

        target = rng.randint(-20, 20)

        got = mod.two_sum(nums, target)
        expected = brute_two_sum(nums, target)

        if expected:
            assert len(got) == 2
            i, j = got
            
            assert 0 <= i < j < len(nums)
            assert nums[i] + nums[j] == target
        else:
            assert got == []


# max_subarray test


def test_max_subarray() -> None:
    assert mod.max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    assert mod.max_subarray([1, 2, 3, 4]) == 10

    # All negative numbers
    assert mod.max_subarray([-1, -2, -3]) == -1

    # Single element
    assert mod.max_subarray([5]) == 5


# randomized max_subarray test


def test_max_subarray_random() -> None:
    rng = random.Random(75)

    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(0, 15))]

        assert mod.max_subarray(nums) == brute_max_subarray(nums), nums


# product_except test


def test_product_except_self() -> None:
    assert mod.product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]

    # Empty array
    assert mod.product_except_self([]) == []

    # Single element
    assert mod.product_except_self([5]) == [1]

    # Negative numbers
    assert mod.product_except_self([-1, 2, -3, 4]) == [-24, 12, -8, 6]

    # One zero
    assert mod.product_except_self([1, 2, 0, 4]) == [0, 0, 8, 0]

    # Multiple zeros
    assert mod.product_except_self([0, 0, 3]) == [0, 0, 0]

    # Duplicate values
    assert mod.product_except_self([2, 2, 2]) == [4, 4, 4]


# randomized testing for product_except


def test_product_except_self_random() -> None:
    rng = random.Random(76)

    for _ in range(300):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]

        expected = brute_product_except_self(nums)

        assert mod.product_except_self(nums) == expected, nums
