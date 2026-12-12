"""Unit and randomized brute-force tests for algorithms/dp/template.py."""

from __future__ import annotations

import math
import random
from collections import deque
from functools import cache

from tests._loader import load_module

dp = load_module("algorithms/dp/template.py")


# ---------------------------------------------------------------------------
# Brute-force / reference oracles
# ---------------------------------------------------------------------------


def _brute_climbing_stairs(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    return _brute_climbing_stairs(n - 1) + _brute_climbing_stairs(n - 2)


def _brute_house_robber(nums: list[int]) -> int:
    n = len(nums)
    best = 0
    for mask in range(1 << n):
        if mask & (mask << 1):
            continue
        total = sum(nums[i] for i in range(n) if (mask >> i) & 1)
        if total > best:
            best = total
    return best


def _brute_coin_change(coins: list[int], amount: int) -> int:
    if amount == 0:
        return 0
    visited = {0}
    queue = deque([(0, 0)])
    while queue:
        cur, steps = queue.popleft()
        for c in coins:
            nxt = cur + c
            if nxt == amount:
                return steps + 1
            if nxt < amount and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, steps + 1))
    return -1


def _brute_lis(nums: list[int]) -> int:
    n = len(nums)
    best = 0
    for mask in range(1, 1 << n):
        subseq = [nums[i] for i in range(n) if (mask >> i) & 1]
        if all(subseq[i] < subseq[i + 1] for i in range(len(subseq) - 1)):
            best = max(best, len(subseq))
    return best


def _brute_edit_distance(w1: str, w2: str) -> int:
    @cache
    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if w1[i - 1] == w2[j - 1]:
            return solve(i - 1, j - 1)
        return 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))

    return solve(len(w1), len(w2))


def _brute_lcs(t1: str, t2: str) -> int:
    def subsequences(s: str) -> set[str]:
        subs: set[str] = set()
        n = len(s)
        for mask in range(1 << n):
            subs.add("".join(s[i] for i in range(n) if (mask >> i) & 1))
        return subs

    common = subsequences(t1) & subsequences(t2)
    return max(len(sub) for sub in common)


def _brute_knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)
    best = 0
    for mask in range(1 << n):
        w = sum(weights[i] for i in range(n) if (mask >> i) & 1)
        if w <= capacity:
            v = sum(values[i] for i in range(n) if (mask >> i) & 1)
            if v > best:
                best = v
    return best


def _brute_word_break(s: str, word_dict: set[str]) -> bool:
    def can_break(start: int) -> bool:
        if start == len(s):
            return True
        for end in range(start + 1, len(s) + 1):
            if s[start:end] in word_dict and can_break(end):
                return True
        return False

    return can_break(0)


def _brute_max_subarray_sum(nums: list[int]) -> int:
    best = nums[0]
    for i in range(len(nums)):
        running = 0
        for j in range(i, len(nums)):
            running += nums[j]
            if running > best:
                best = running
    return best


# ---------------------------------------------------------------------------
# Fibonacci and climbing stairs
# ---------------------------------------------------------------------------


def test_fibonacci_base_and_consistency() -> None:
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    for i, val in enumerate(expected):
        assert dp.fibonacci_dp(i) == val
        assert dp.fibonacci_optimized(i) == val

    assert dp.fibonacci_dp(20) == 6765
    assert dp.fibonacci_optimized(20) == 6765

    for n in range(2, 31):
        a = dp.fibonacci_dp(n)
        b = dp.fibonacci_optimized(n)
        assert a == b
        assert a == dp.fibonacci_dp(n - 1) + dp.fibonacci_dp(n - 2)


def test_climbing_stairs() -> None:
    assert dp.climbing_stairs(0) == 0
    assert dp.climbing_stairs(1) == 1
    assert dp.climbing_stairs(2) == 2
    assert dp.climbing_stairs(3) == 3
    assert dp.climbing_stairs(5) == 8

    for n in range(1, 13):
        assert dp.climbing_stairs(n) == _brute_climbing_stairs(n)
        assert dp.climbing_stairs(n) == dp.fibonacci_dp(n + 1)


# ---------------------------------------------------------------------------
# House robber
# ---------------------------------------------------------------------------


def test_house_robber_edge_cases() -> None:
    assert dp.house_robber([]) == 0
    assert dp.house_robber([0]) == 0
    assert dp.house_robber([7]) == 7
    assert dp.house_robber([2, 7]) == 7
    assert dp.house_robber([7, 2]) == 7
    assert dp.house_robber([5, 5, 5, 5]) == 10
    assert dp.house_robber([2, 7, 9, 3, 1]) == 12
    assert dp.house_robber([2, 1, 1, 2]) == 4


def test_house_robber_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        n = rng.randint(0, 13)
        nums = [rng.randint(0, 50) for _ in range(n)]
        assert dp.house_robber(nums) == _brute_house_robber(nums)


# ---------------------------------------------------------------------------
# Coin change
# ---------------------------------------------------------------------------


def test_coin_change_edge_cases() -> None:
    assert dp.coin_change([], 0) == 0
    assert dp.coin_change([1, 2, 5], 0) == 0
    assert dp.coin_change([], 5) == -1
    assert dp.coin_change([2, 4], 7) == -1
    assert dp.coin_change([5], 3) == -1
    assert dp.coin_change([1, 3, 4], 6) == 2
    assert dp.coin_change([1, 2, 5], 11) == 3
    assert dp.coin_change([2, 2, 5], 4) == 2


def test_coin_change_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        k = rng.randint(0, 4)
        coins = [rng.randint(1, 10) for _ in range(k)]
        amount = rng.randint(0, 25)
        assert dp.coin_change(coins, amount) == _brute_coin_change(coins, amount)


# ---------------------------------------------------------------------------
# Longest increasing subsequence
# ---------------------------------------------------------------------------


def test_lis_edge_cases() -> None:
    assert dp.longest_increasing_subsequence([]) == 0
    assert dp.longest_increasing_subsequence([42]) == 1
    assert dp.longest_increasing_subsequence([-5]) == 1
    assert dp.longest_increasing_subsequence([5, 5, 5, 5]) == 1
    assert dp.longest_increasing_subsequence([5, 4, 3, 2, 1]) == 1
    assert dp.longest_increasing_subsequence([1, 2, 3, 4, 5]) == 5
    assert dp.longest_increasing_subsequence([-10, -3, -5, -1, 0]) == 4
    assert dp.longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_lis_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        n = rng.randint(0, 12)
        nums = [rng.randint(-10, 10) for _ in range(n)]
        assert dp.longest_increasing_subsequence(nums) == _brute_lis(nums)


# ---------------------------------------------------------------------------
# Unique paths
# ---------------------------------------------------------------------------


def test_unique_paths() -> None:
    assert dp.unique_paths(1, 1) == 1
    assert dp.unique_paths(1, 5) == 1
    assert dp.unique_paths(5, 1) == 1
    assert dp.unique_paths(2, 2) == 2
    assert dp.unique_paths(3, 7) == 28

    for m in range(1, 12):
        for n in range(1, 12):
            expected = math.comb(m + n - 2, m - 1)
            assert dp.unique_paths(m, n) == expected
            assert dp.unique_paths_optimized(m, n) == expected
            assert dp.unique_paths(m, n) == dp.unique_paths(n, m)


# ---------------------------------------------------------------------------
# Edit distance & LCS
# ---------------------------------------------------------------------------


def test_edit_distance_edge_cases() -> None:
    assert dp.edit_distance("", "") == 0
    assert dp.edit_distance("", "abc") == 3
    assert dp.edit_distance("abc", "") == 3
    assert dp.edit_distance("abc", "abc") == 0
    assert dp.edit_distance("a", "b") == 1
    assert dp.edit_distance("horse", "ros") == 3
    assert dp.edit_distance("intention", "execution") == 5


def test_edit_distance_randomized() -> None:
    rng = random.Random(2026)
    alphabet = "abcd"
    for _ in range(150):
        w1 = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 8)))
        w2 = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 8)))
        w3 = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 8)))

        d12 = dp.edit_distance(w1, w2)
        assert d12 == _brute_edit_distance(w1, w2)
        assert d12 == dp.edit_distance(w2, w1)
        assert dp.edit_distance(w1, w1) == 0
        assert dp.edit_distance(w1, w3) <= d12 + dp.edit_distance(w2, w3)


def test_lcs_edge_cases() -> None:
    assert dp.longest_common_subsequence("", "") == 0
    assert dp.longest_common_subsequence("", "abc") == 0
    assert dp.longest_common_subsequence("abc", "") == 0
    assert dp.longest_common_subsequence("abc", "def") == 0
    assert dp.longest_common_subsequence("abc", "abc") == 3
    assert dp.longest_common_subsequence("abcde", "ace") == 3
    assert dp.longest_common_subsequence("aaaa", "aa") == 2


def test_lcs_randomized() -> None:
    rng = random.Random(2026)
    alphabet = "abcd"
    for _ in range(150):
        t1 = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 8)))
        t2 = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 8)))
        res = dp.longest_common_subsequence(t1, t2)
        assert res == _brute_lcs(t1, t2)
        assert res == dp.longest_common_subsequence(t2, t1)


# ---------------------------------------------------------------------------
# 0/1 Knapsack
# ---------------------------------------------------------------------------


def test_knapsack_01_edge_cases() -> None:
    assert dp.knapsack_01([], [], 0) == 0
    assert dp.knapsack_01([], [], 10) == 0
    assert dp.knapsack_01([5, 6], [10, 20], 0) == 0
    assert dp.knapsack_01([5, 6], [10, 20], 4) == 0
    assert dp.knapsack_01([4], [10], 4) == 10
    assert dp.knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert dp.knapsack_01([0, 2], [5, 3], 1) == 5


def test_knapsack_01_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        n = rng.randint(0, 11)
        weights = [rng.randint(0, 10) for _ in range(n)]
        values = [rng.randint(0, 50) for _ in range(n)]
        capacity = rng.randint(0, 20)
        assert dp.knapsack_01(weights, values, capacity) == _brute_knapsack_01(
            weights, values, capacity
        )


# ---------------------------------------------------------------------------
# Word break
# ---------------------------------------------------------------------------


def test_word_break_edge_cases() -> None:
    assert dp.word_break("", set()) is True
    assert dp.word_break("", {"a"}) is True
    assert dp.word_break("a", set()) is False
    assert dp.word_break("leetcode", {"leet", "code"}) is True
    assert dp.word_break("applepenapple", {"apple", "pen"}) is True
    assert dp.word_break("catsandog", {"cats", "dog", "sand", "and", "cat"}) is False
    assert dp.word_break("aaaaaaa", {"aaaa", "aaa"}) is True
    assert dp.word_break("aaaaaaa", {"aaaa", "aa"}) is False


def test_word_break_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 10)))
        dict_size = rng.randint(0, 6)
        word_dict = {
            "".join(rng.choice("ab") for _ in range(rng.randint(1, 4))) for _ in range(dict_size)
        }
        assert dp.word_break(s, word_dict) is _brute_word_break(s, word_dict)


# ---------------------------------------------------------------------------
# Max subarray sum
# ---------------------------------------------------------------------------


def test_max_subarray_sum_edge_cases() -> None:
    assert dp.max_subarray_sum([0]) == 0
    assert dp.max_subarray_sum([7]) == 7
    assert dp.max_subarray_sum([-3]) == -3
    assert dp.max_subarray_sum([-5, -2, -8]) == -2
    assert dp.max_subarray_sum([5, 5, 5]) == 15
    assert dp.max_subarray_sum([1, 2, 3, 4]) == 10
    assert dp.max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_max_subarray_sum_randomized() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        n = rng.randint(1, 40)
        nums = [rng.randint(-50, 50) for _ in range(n)]
        assert dp.max_subarray_sum(nums) == _brute_max_subarray_sum(nums)
