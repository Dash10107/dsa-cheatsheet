"""Unit and randomized differential tests for KMP, Z-Algorithm, Rolling Hash, and Manacher."""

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
