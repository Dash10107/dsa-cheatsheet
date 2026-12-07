"""
Linear-time String Algorithms templates.

Includes:
- `prefix_function` & `kmp_search`: O(N + M) KMP pattern matching & border lengths
- `z_function` & `z_search`: O(N) Z-array (LCP of each suffix with full string)
- `DoubleRollingHash`: Anti-hack double-modulus polynomial hash with randomized base (O(1) substring hash)
- `manacher`, `longest_palindromic_substring`, `count_palindromic_substrings`: O(N) palindromes
"""

from __future__ import annotations

import random


def prefix_function(s: str) -> list[int]:
    """Return KMP prefix function pi[i] = longest proper prefix of s[:i+1] that is also a suffix."""
    n = len(s)
    pi = [0] * n
    j = 0
    for i in range(1, n):
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    return pi


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return all 0-based starting indices where `pattern` occurs in `text` (O(N + M))."""
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    matches: list[int] = []
    j = 0
    m = len(pattern)
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
            if j == m:
                matches.append(i - m + 1)
                j = pi[j - 1]
    return matches


def z_function(s: str) -> list[int]:
    """Return Z-array where z[i] = LCP(s, s[i:]) for i > 0 and z[0] = len(s)."""
    n = len(s)
    if n == 0:
        return []
    z = [0] * n
    z[0] = n
    left = right = 0
    for i in range(1, n):
        if i <= right:
            z[i] = min(right - i + 1, z[i - left])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > right:
            left = i
            right = i + z[i] - 1
    return z


class DoubleRollingHash:
    """
    Anti-hack Double Polynomial Rolling Hash.
    Uses two large prime moduli + randomized per-instance base.
    All substring queries use half-open Python slice semantics [left, right).
    """

    MOD1 = 1_000_000_007
    MOD2 = 1_000_000_009

    def __init__(self, s: str, base: int | None = None) -> None:
        self.n = len(s)
        self.base = base if base is not None else random.randint(257, 1_000_000)
        m1, m2, b = self.MOD1, self.MOD2, self.base
        h1 = [0] * (self.n + 1)
        h2 = [0] * (self.n + 1)
        p1 = [1] * (self.n + 1)
        p2 = [1] * (self.n + 1)
        for i, ch in enumerate(s):
            code = ord(ch)
            h1[i + 1] = (h1[i] * b + code) % m1
            h2[i + 1] = (h2[i] * b + code) % m2
            p1[i + 1] = (p1[i] * b) % m1
            p2[i + 1] = (p2[i] * b) % m2
        self.h1, self.h2 = h1, h2
        self.p1, self.p2 = p1, p2

    def get(self, left: int, right: int) -> tuple[int, int]:
        """Return double hash of half-open slice s[left:right] in O(1)."""
        length = right - left
        v1 = (self.h1[right] - self.h1[left] * self.p1[length]) % self.MOD1
        v2 = (self.h2[right] - self.h2[left] * self.p2[length]) % self.MOD2
        return v1, v2

    def equals(self, l1: int, r1: int, l2: int, r2: int) -> bool:
        """O(1) equality check for s[l1:r1] == s[l2:r2]."""
        return (r1 - l1) == (r2 - l2) and self.get(l1, r1) == self.get(l2, r2)


def manacher(s: str) -> list[int]:
    """
    Manacher's algorithm on transformed string `#c0#c1#...#`.
    `p[i]` equals the exact length of the longest palindrome in `s` centered at transformed index `i`.
    """
    if not s:
        return []
    t = "#" + "#".join(s) + "#"
    m = len(t)
    p = [0] * m
    center = right = 0
    for i in range(m):
        if i < right:
            mirror = 2 * center - i
            p[i] = min(right - i, p[mirror])
        while i + p[i] + 1 < m and i - p[i] - 1 >= 0 and t[i + p[i] + 1] == t[i - p[i] - 1]:
            p[i] += 1
        if i + p[i] > right:
            center = i
            right = i + p[i]
    return p


def longest_palindromic_substring(s: str) -> str:
    """Return longest palindromic substring of `s` in O(N) time."""
    if not s:
        return ""
    p = manacher(s)
    best_len = 0
    best_center = 0
    for i, radius in enumerate(p):
        if radius > best_len:
            best_len = radius
            best_center = i
    start = (best_center - best_len) // 2
    return s[start : start + best_len]


def count_palindromic_substrings(s: str) -> int:
    """Count total palindromic substrings of `s` in O(N) time."""
    return sum((radius + 1) // 2 for radius in manacher(s))


if __name__ == "__main__":
    assert kmp_search("ababcababa", "aba") == [0, 5, 7]
    assert z_function("aabxaab") == [7, 1, 0, 0, 3, 1, 0]
    rh = DoubleRollingHash("abacaba")
    assert rh.equals(0, 3, 4, 7) and not rh.equals(0, 3, 1, 4)
    assert longest_palindromic_substring("babad") in ("bab", "aba")
    assert count_palindromic_substrings("aaa") == 6
    print("String algorithms smoke test passed.")
