"""Exhaustive and randomized differential tests for SparseTable."""

from __future__ import annotations

import functools
import math
import operator
import random

import pytest

from tests._loader import load_module

st_mod = load_module("data-structures/sparse-table/template.py")


def test_sparse_table_exhaustive_idempotent() -> None:
    rng = random.Random(7)
    arr = [rng.randint(1, 500) for _ in range(35)]

    st_min = st_mod.SparseTable(arr, min)
    st_max = st_mod.SparseTable(arr, max)
    st_gcd = st_mod.SparseTable(arr, math.gcd)
    st_and = st_mod.SparseTable(arr, operator.and_)
    st_or = st_mod.SparseTable(arr, operator.or_)

    for l in range(len(arr)):
        for r in range(l, len(arr)):
            sub = arr[l : r + 1]
            assert st_min.query(l, r) == min(sub)
            assert st_max.query(l, r) == max(sub)
            assert st_gcd.query(l, r) == functools.reduce(math.gcd, sub)
            assert st_and.query(l, r) == functools.reduce(operator.and_, sub)
            assert st_or.query(l, r) == functools.reduce(operator.or_, sub)


def test_sparse_table_associative_sum_and_bounds() -> None:
    arr = [5, -2, 8, 1, 9, -4, 3]
    st_sum = st_mod.SparseTable(arr, operator.add)
    for l in range(len(arr)):
        for r in range(l, len(arr)):
            assert st_sum.query_associative(l, r, 0) == sum(arr[l : r + 1])

    with pytest.raises(IndexError):
        st_sum.query(3, 2)
    with pytest.raises(IndexError):
        st_sum.query(0, len(arr))
