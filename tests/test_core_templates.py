"""Unit tests for core data structure and algorithm Python templates."""

from __future__ import annotations

from tests._loader import load_module

dsu_mod = load_module("data-structures/disjoint-set/template.py")
sw_mod = load_module("algorithms/sliding-window/template.py")
bs_mod = load_module("algorithms/binary-search/template.py")


def test_union_find_connectivity() -> None:
    uf = dsu_mod.UnionFind(5)
    assert uf.count_components() == 5
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False
    assert uf.connected(0, 2) is True
    assert uf.connected(0, 3) is False
    assert uf.count_components() == 3


def test_union_find_problems() -> None:
    assert dsu_mod.find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert dsu_mod.find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]


def test_sliding_window_templates() -> None:
    assert sw_mod.fixed_size_window([2, 1, 5, 1, 3, 2], 3) == 9
    assert sw_mod.fixed_size_window([1, 2], 5) == 0
    assert sw_mod.variable_size_window([1, 2, 3, 1, 1, 1, 1], 4) == 4
    assert sw_mod.longest_substring_without_repeating("abcabcbb") == 3
    assert sw_mod.longest_substring_without_repeating("") == 0
    assert sw_mod.longest_substring_without_repeating("bbbbb") == 1


def test_binary_search_templates() -> None:
    arr = [1, 3, 5, 7, 9, 11]
    assert bs_mod.binary_search(arr, 7) == 3
    assert bs_mod.binary_search(arr, 4) == -1
    assert bs_mod.binary_search([], 1) == -1
