"""Boundary cases and exhaustive checks on short sliding windows."""

from itertools import product

import pytest

from tests._loader import load_module

sw = load_module("algorithms/sliding-window/template.py")


@pytest.mark.parametrize(
    ("source", "target", "expected"),
    [
        ("ABCAAB", "AAB", "AAB"),
        ("ABC", "AA", ""),
        ("AB", "ABC", ""),
        ("CAB", "ABC", "CAB"),
        ("", "A", ""),
        ("ABC", "", ""),
        ("", "", ""),
    ],
)
def test_minimum_window(source, target, expected):
    assert sw.minimum_window_substring(source, target) == expected


def test_fixed_window_boundaries():
    assert sw.fixed_size_window([-5, -1, -3], 2) == -4
    assert sw.fixed_size_window([2, 4], 2) == 6
    assert sw.fixed_size_window([2, 4], 0) == 0
    assert sw.fixed_size_window([2, 4], -1) == 0


def test_variable_window_boundaries():
    assert sw.variable_size_window([4, 5], 3) == 0
    assert sw.variable_size_window([1, 2, 4], 3) == 2
    assert sw.variable_size_window([3], 3) == 1


def test_window_sums_against_all_slices():
    for size in range(5):
        for values in product(range(3), repeat=size):
            slices = [values[i:j] for i in range(size) for j in range(i + 1, size + 1)]
            for k in range(1, size + 2):
                expected = max((sum(s) for s in slices if len(s) == k), default=0)
                assert sw.fixed_size_window(values, k) == expected
            for target in range(5):
                expected = max((len(s) for s in slices if sum(s) <= target), default=0)
                assert sw.variable_size_window(values, target) == expected


def test_unique_substring_against_all_slices():
    for size in range(6):
        for letters in product("abc", repeat=size):
            source = "".join(letters)
            slices = (source[i:j] for i in range(size) for j in range(i + 1, size + 1))
            expected = max((len(s) for s in slices if len(set(s)) == len(s)), default=0)
            assert sw.longest_substring_without_repeating(source) == expected
