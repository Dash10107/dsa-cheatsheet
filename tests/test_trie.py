"""Unit and randomized differential tests for Trie and BinaryXorTrie."""

from __future__ import annotations

import random

import pytest

from tests._loader import load_module

trie_mod = load_module("data-structures/trie/template.py")


def test_prefix_trie_operations() -> None:
    t = trie_mod.Trie()
    t.insert("apple")
    t.insert("app")
    t.insert("app")
    t.insert("apex")

    assert t.search("app")
    assert not t.search("ap")
    assert t.starts_with("ap")
    assert t.count_words_equal_to("app") == 2
    assert t.count_words_starting_with("ap") == 4

    assert t.erase("app") is True
    assert t.count_words_equal_to("app") == 1
    assert t.erase("app") is True
    assert t.search("app") is False
    assert t.erase("app") is False
    assert t.count_words_starting_with("app") == 1  # only "apple"


def test_binary_xor_trie_randomized_against_bruteforce() -> None:
    rng = random.Random(42)
    xt = trie_mod.BinaryXorTrie(max_bit=12)
    bag: list[int] = []

    with pytest.raises(ValueError):
        xt.max_xor(0)

    for _ in range(300):
        op = rng.random()
        if op < 0.55 or not bag:
            v = rng.randint(0, (1 << 12) - 1)
            xt.insert(v)
            bag.append(v)
        elif op < 0.75:
            idx = rng.randrange(len(bag))
            v = bag.pop(idx)
            xt.remove(v)
        else:
            q = rng.randint(0, (1 << 12) - 1)
            assert xt.max_xor(q) == max(q ^ y for y in bag)
            assert xt.min_xor(q) == min(q ^ y for y in bag)
            lim = rng.randint(0, (1 << 12) + 5)
            assert xt.count_xor_less_than(q, lim) == sum((q ^ y) < lim for y in bag)
        assert len(xt) == len(bag)
