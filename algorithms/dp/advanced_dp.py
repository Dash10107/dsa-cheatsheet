"""
Advanced Dynamic Programming templates for interviews & competitive programming.

Includes:
- `lis_reconstruct`: O(N log N) Longest Increasing / Non-Decreasing Subsequence with reconstruction
- `knapsack_01`, `knapsack_unbounded`, `knapsack_bounded`: 1D space-optimized & binary-splitting
- `tsp_min_cost`: O(N^2 * 2^N) Bitmask DP (Traveling Salesman)
- `min_rides_bitmask`: O(N * 2^N) Bin-Packing / CSES Elevator Rides Bitmask DP
- `count_no_adjacent_equal_digits`: Digit DP template (CSES Counting Numbers)
- `matrix_chain_min_cost`: O(N^3) Interval DP template
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Sequence
from functools import cache

INF = 10**18


def lis_reconstruct(nums: Sequence[int], strictly_increasing: bool = True) -> list[int]:
    """Return an actual Longest Increasing (or Non-Decreasing) Subsequence in O(N log N)."""
    if not nums:
        return []
    tails: list[int] = []
    tail_idx: list[int] = []
    parent = [-1] * len(nums)
    search = bisect_left if strictly_increasing else bisect_right

    for i, x in enumerate(nums):
        pos = search(tails, x)
        if pos == len(tails):
            tails.append(x)
            tail_idx.append(i)
        else:
            tails[pos] = x
            tail_idx[pos] = i
        if pos > 0:
            parent[i] = tail_idx[pos - 1]

    seq: list[int] = []
    cur = tail_idx[-1]
    while cur != -1:
        seq.append(nums[cur])
        cur = parent[cur]
    seq.reverse()
    return seq


def knapsack_01(weights: Sequence[int], values: Sequence[int], capacity: int) -> int:
    """0/1 Knapsack in O(N * W) time, O(W) space (iterate capacity backwards)."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            cand = dp[c - w] + v
            if cand > dp[c]:
                dp[c] = cand
    return dp[capacity]


def knapsack_unbounded(weights: Sequence[int], values: Sequence[int], capacity: int) -> int:
    """Unbounded Knapsack in O(N * W) time, O(W) space (iterate capacity forwards)."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(w, capacity + 1):
            cand = dp[c - w] + v
            if cand > dp[c]:
                dp[c] = cand
    return dp[capacity]


def knapsack_bounded(
    weights: Sequence[int], values: Sequence[int], counts: Sequence[int], capacity: int
) -> int:
    """Bounded Knapsack in O(N * W * log(max_count)) using binary splitting into 0/1 bundles."""
    split_w: list[int] = []
    split_v: list[int] = []
    for w, v, cnt in zip(weights, values, counts):
        k = 1
        rem = cnt
        while rem > 0:
            take = min(k, rem)
            split_w.append(w * take)
            split_v.append(v * take)
            rem -= take
            k <<= 1
    return knapsack_01(split_w, split_v, capacity)


def tsp_min_cost(cost: Sequence[Sequence[int]]) -> int:
    """
    Minimum cost Hamiltonian cycle starting and ending at vertex 0 in O(N^2 * 2^N).
    `cost[u][v]` is the directed weight from u to v.
    """
    n = len(cost)
    if n <= 1:
        return 0
    full = (1 << n) - 1
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0

    for mask in range(1, full + 1):
        if not (mask & 1):
            continue
        row = dp[mask]
        for u in range(n):
            du = row[u]
            if du == INF:
                continue
            rem = full ^ mask
            while rem:
                low = rem & -rem
                v = low.bit_length() - 1
                nmask = mask | low
                cand = du + cost[u][v]
                if cand < dp[nmask][v]:
                    dp[nmask][v] = cand
                rem ^= low

    return min(dp[full][u] + cost[u][0] for u in range(1, n))


def min_rides_bitmask(weights: Sequence[int], limit: int) -> int:
    """
    Minimum number of bins/rides of capacity `limit` to carry all items in O(N * 2^N).
    Solves CSES Elevator Rides by storing `(rides_used, current_ride_weight)` per subset mask.
    """
    n = len(weights)
    if n == 0:
        return 0
    dp = [(n + 1, 0)] * (1 << n)
    dp[0] = (1, 0)
    for mask in range(1, 1 << n):
        best = (n + 1, 0)
        rem = mask
        while rem:
            low = rem & -rem
            i = low.bit_length() - 1
            rides, cur_w = dp[mask ^ low]
            w = weights[i]
            cand = (rides, cur_w + w) if cur_w + w <= limit else (rides + 1, w)
            if cand < best:
                best = cand
            rem ^= low
        dp[mask] = best
    return dp[(1 << n) - 1][0]


def count_no_adjacent_equal_digits(high: int) -> int:
    """
    Digit DP template: count integers in [0, high] with no two equal adjacent digits
    (CSES Counting Numbers). Handles leading zeros cleanly via `started` flag.
    """
    if high < 0:
        return 0
    digits = [int(ch) for ch in str(high)]
    n = len(digits)

    @cache
    def dfs(pos: int, prev: int, tight: bool, started: bool) -> int:
        if pos == n:
            return 1
        upper = digits[pos] if tight else 9
        total = 0
        for d in range(upper + 1):
            if started and d == prev:
                continue
            n_started = started or (d != 0)
            n_prev = d if n_started else -1
            total += dfs(pos + 1, n_prev, tight and (d == upper), n_started)
        return total

    return dfs(0, -1, True, False)


def matrix_chain_min_cost(dims: Sequence[int]) -> int:
    """
    Interval DP template: minimum scalar multiplications to multiply matrices A_0..A_{m-1}
    where matrix A_i has dimensions `dims[i] x dims[i + 1]` in O(M^3).
    """
    m = len(dims) - 1
    if m <= 1:
        return 0
    dp = [[0] * m for _ in range(m)]
    for length in range(2, m + 1):
        for l in range(m - length + 1):
            r = l + length - 1
            best = INF
            dl, dr1 = dims[l], dims[r + 1]
            for k in range(l, r):
                cand = dp[l][k] + dp[k + 1][r] + dl * dims[k + 1] * dr1
                if cand < best:
                    best = cand
            dp[l][r] = best
    return dp[0][m - 1]


if __name__ == "__main__":
    assert lis_reconstruct([10, 9, 2, 5, 3, 7, 101, 18]) == [2, 3, 7, 18]
    assert min_rides_bitmask([4, 8, 6, 1], 10) == 2
    assert count_no_adjacent_equal_digits(100) == 91
    assert matrix_chain_min_cost([10, 30, 5, 60]) == 4500
    print("Advanced DP smoke test passed.")
