"""Randomized differential tests for pure-Python SortedList."""

from __future__ import annotations

import bisect
import random

import pytest

from tests._loader import load_module

sl_mod = load_module("data-structures/sorted-list/template.py")


def test_sorted_list_randomized_against_bisect() -> None:
    rng = random.Random(1234)
    # Small load factor forces frequent splits & merges
    sl = sl_mod.SortedList(load=8)
    ref: list[int] = []

    for _ in range(500):
        op = rng.random()
        if op < 0.45 or not ref:
            v = rng.randint(-30, 30)
            sl.add(v)
            bisect.insort(ref, v)
        elif op < 0.65:
            v = rng.choice(ref) if rng.random() < 0.7 else rng.randint(-35, 35)
            got = sl.discard(v)
            if v in ref:
                ref.remove(v)
                assert got is True
            else:
                assert got is False
        elif op < 0.80:
            idx = rng.randint(-len(ref), len(ref) - 1)
            assert sl.pop(idx) == ref.pop(idx)
        else:
            v = rng.randint(-35, 35)
            assert (v in sl) == (v in ref)
            assert sl.bisect_left(v) == bisect.bisect_left(ref, v)
            assert sl.bisect_right(v) == bisect.bisect_right(ref, v)
            assert sl.count(v) == ref.count(v)
            idx = rng.randint(-len(ref), len(ref) - 1)
            assert sl[idx] == ref[idx]

        assert len(sl) == len(ref)
    assert list(sl) == ref

    with pytest.raises(ValueError):
        sl.remove(999999)


def test_coordinate_compressor() -> None:
    cc_mod = load_module("utils/coord_compress.py")
    raw = [10**12, -10**9, 42, 42, 0, -10**9]
    cc = cc_mod.CoordinateCompressor(raw)
    assert len(cc) == 4
    assert cc.compress_all(raw) == [3, 0, 2, 2, 1, 0]
    assert cc.original(0) == -10**9
    assert cc.original(3) == 10**12
    assert cc.lower_bound(10) == 2
    assert cc.upper_bound(42) == 3
