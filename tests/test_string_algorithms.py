"""Unit and randomized differential tests for KMP, Z-Algorithm, Rolling Hash, Manacher, and Aho-Corasick."""

from __future__ import annotations

import random

from tests._loader import load_module

sa = load_module("algorithms/string-algorithms/template.py")


def test_kmp_and_z_against_bruteforce() -> None:
    rng = random.Random(19)
    for _ in range(30):
        s = "".join(rng.choice("ab") for _ in range(40))
        pat = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))

        expected_matches = [i for i in range(len(s) - len(pat) + 1) if s[i : i + len(pat)] == pat]
        assert sa.kmp_search(s, pat) == expected_matches

        z = sa.z_function(s)
        for i in range(len(s)):
            lcp = 0
            while i + lcp < len(s) and s[lcp] == s[i + lcp]:
                lcp += 1
            assert z[i] == lcp


def test_double_rolling_hash_all_pairs() -> None:
    s = "abacabadabacaba"
    rh = sa.DoubleRollingHash(s)
    n = len(s)
    for length in (1, 2, 4, 7):
        for i in range(n - length + 1):
            for j in range(i, n - length + 1):
                assert rh.equals(i, i + length, j, j + length) == (
                    s[i : i + length] == s[j : j + length]
                )


def test_manacher_against_bruteforce() -> None:
    rng = random.Random(29)
    for _ in range(25):
        s = "".join(rng.choice("abc") for _ in range(30))
        palindromes = [
            s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1]
        ]
        max_len = max(len(p) for p in palindromes)
        got = sa.longest_palindromic_substring(s)
        assert got == got[::-1] and len(got) == max_len and got in s
        assert sa.count_palindromic_substrings(s) == len(palindromes)


def _naive_count(text: str, pattern: str) -> int:
    if not pattern:
        return len(text) + 1
    m = len(pattern)
    return sum(1 for i in range(len(text) - m + 1) if text[i : i + m] == pattern)


def test_aho_corasick_edge_cases() -> None:
    # Empty pattern list
    empty_ac = sa.AhoCorasick()
    assert empty_ac.count_occurrences("abc") == []
    assert empty_ac.find_present("abc") == []

    # Empty text & no matches
    ac = sa.AhoCorasick()
    patterns = ["a", "ab", "bc", "z"]
    for p in patterns:
        ac.add_pattern(p)
    ac.build()
    assert ac.count_occurrences("") == [0, 0, 0, 0]
    assert ac.find_present("") == [False, False, False, False]
    assert ac.count_occurrences("def") == [0, 0, 0, 0]

    # Single-char and full-match edge cases
    single_ac = sa.AhoCorasick()
    single_ac.add_pattern("a")
    single_ac.add_pattern("aaaaa")
    single_ac.add_pattern("aa")
    single_ac.add_pattern("aa")  # duplicate
    single_ac.add_pattern("a")  # duplicate
    assert single_ac.count_occurrences("a") == [1, 0, 0, 0, 1]
    assert single_ac.count_occurrences("aaaaa") == [5, 1, 4, 4, 5]
    assert single_ac.find_present("aaaaa") == [True, True, True, True, True]

    # Overlapping suffix/prefix chains
    overlap_ac = sa.AhoCorasick()
    overlap_pats = ["he", "she", "hers", "his", "ers", "s", "he"]
    for i, p in enumerate(overlap_pats):
        assert overlap_ac.add_pattern(p) == i
    assert overlap_ac.count_occurrences("ushers") == [
        _naive_count("ushers", p) for p in overlap_pats
    ]

    # Adding a pattern after build() invalidates cached state and rebuilds cleanly
    overlap_ac.add_pattern("ushers")
    assert overlap_ac.count_occurrences("ushers") == [
        _naive_count("ushers", p) for p in [*overlap_pats, "ushers"]
    ]


def test_aho_corasick_against_bruteforce() -> None:
    rng = random.Random(124)
    for _ in range(40):
        alphabet = rng.choice(["ab", "abc", "abcd"])
        text_len = rng.randint(0, 60)
        text = "".join(rng.choice(alphabet) for _ in range(text_len))
        num_patterns = rng.randint(1, 20)
        patterns = [
            "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 6)))
            for _ in range(num_patterns)
        ]
        # Force duplicate dictionary patterns frequently
        if patterns:
            patterns.extend(rng.choices(patterns, k=rng.randint(0, 5)))

        ac = sa.AhoCorasick()
        for p in patterns:
            ac.add_pattern(p)
        ac.build()

        expected = [_naive_count(text, p) for p in patterns]
        assert ac.count_occurrences(text) == expected
        assert ac.find_present(text) == [c > 0 for c in expected]
