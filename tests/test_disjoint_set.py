"""Connectivity and consistency checks for the disjoint-set templates."""

import pytest

from tests._loader import load_module

dsu = load_module("data-structures/disjoint-set/template.py")


def test_find_compresses_paths_and_duplicate_union_preserves_size() -> None:
    uf = dsu.UnionFindWithPathCompression(5)
    uf.union(0, 1)
    uf.union(2, 3)
    uf.union(0, 2)
    root = uf.find(3)
    assert root == uf.find(0)
    assert uf.parent[3] == root
    uf.union(3, 1)
    assert uf.size[root] == 4
    assert uf.find(4) != root


def test_accounts_merge_uses_shared_emails_not_names() -> None:
    accounts = [
        ["Sam", "b@example.org", "a@example.org", "b@example.org"],
        ["Sam", "c@example.org", "b@example.org"],
        ["Sam", "d@example.org"],
    ]
    assert sorted(dsu.accounts_merge(accounts)) == [
        ["Sam", "a@example.org", "b@example.org", "c@example.org"],
        ["Sam", "d@example.org"],
    ]


def test_valid_tree_requires_connectivity_and_no_cycles() -> None:
    assert dsu.valid_tree(1, [])
    assert dsu.valid_tree(4, [[0, 1], [0, 2], [2, 3]])
    assert not dsu.valid_tree(4, [[0, 1], [2, 3]])
    # Exactly n - 1 edges, but vertex 3 is isolated.
    assert not dsu.valid_tree(4, [[0, 1], [1, 2], [2, 0]])


def test_division_handles_unknown_and_disconnected_variables() -> None:
    results = dsu.calc_equation(
        [["a", "b"], ["b", "c"], ["x", "y"]],
        [2.0, 3.0, 4.0],
        [["a", "c"], ["c", "a"], ["b", "b"], ["a", "y"], ["z", "z"]],
    )
    assert results == pytest.approx([6.0, 1 / 6, 1.0, -1.0, -1.0])


def test_equations_detect_indirect_and_self_contradictions() -> None:
    assert dsu.equations_possible(["a==b", "b!=c", "c==c"])
    assert not dsu.equations_possible(["a!=c", "a==b", "b==c"])
    assert not dsu.equations_possible(["a!=a"])
