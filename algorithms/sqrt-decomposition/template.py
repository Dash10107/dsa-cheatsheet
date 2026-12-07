"""
Square-Root Decomposition, Step-Size Bucketing, and Mo's Algorithm templates.

Includes:
- `SqrtBlockArray`: O(sqrt N) range_add and range_sum block decomposition
- `apply_strided_range_mul`: Step-size bucketing (k < sqrt(N) strided multiplicative diff array,
  k >= sqrt(N) direct loop) — generalized from LC 3655
- `mo_distinct_count`: Offline range distinct-value queries using Mo's serpentine ordering
"""

from __future__ import annotations

import math
from collections.abc import Sequence

MOD = 10**9 + 7


class SqrtBlockArray:
    """0-indexed Sqrt Block Decomposition supporting O(sqrt N) range_add and range_sum."""

    def __init__(self, arr: Sequence[int]) -> None:
        self.n = len(arr)
        self.b = max(1, math.isqrt(self.n))
        self.arr = list(arr)
        num_blocks = (self.n + self.b - 1) // self.b
        self.block_sum = [0] * num_blocks
        self.block_lazy = [0] * num_blocks
        for i, v in enumerate(self.arr):
            self.block_sum[i // self.b] += v

    def range_add(self, left: int, right: int, delta: int) -> None:
        """Add `delta` to all elements in 0-based inclusive [left, right]."""
        if left > right or self.n == 0:
            return
        b = self.b
        bl, br = left // b, right // b
        if bl == br:
            for i in range(left, right + 1):
                self.arr[i] += delta
            self.block_sum[bl] += delta * (right - left + 1)
            return
        end_l = (bl + 1) * b
        for i in range(left, end_l):
            self.arr[i] += delta
        self.block_sum[bl] += delta * (end_l - left)
        for blk in range(bl + 1, br):
            self.block_lazy[blk] += delta
            self.block_sum[blk] += delta * b
        start_r = br * b
        for i in range(start_r, right + 1):
            self.arr[i] += delta
        self.block_sum[br] += delta * (right - start_r + 1)

    def range_sum(self, left: int, right: int) -> int:
        """Return sum of 0-based inclusive [left, right]."""
        if left > right or self.n == 0:
            return 0
        b = self.b
        bl, br = left // b, right // b
        total = 0
        if bl == br:
            lazy = self.block_lazy[bl]
            for i in range(left, right + 1):
                total += self.arr[i] + lazy
            return total
        end_l = (bl + 1) * b
        lazy_l = self.block_lazy[bl]
        for i in range(left, end_l):
            total += self.arr[i] + lazy_l
        for blk in range(bl + 1, br):
            total += self.block_sum[blk]
        start_r = br * b
        lazy_r = self.block_lazy[br]
        for i in range(start_r, right + 1):
            total += self.arr[i] + lazy_r
        return total


def apply_strided_range_mul(
    nums: Sequence[int],
    queries: Sequence[tuple[int, int, int, int]],
    mod: int = MOD,
) -> list[int]:
    """
    Apply queries `(l, r, k, v)`: for every i in range(l, r + 1, k), multiply `arr[i]` by `v % mod`.
    Assumes `mod` is prime and `v % mod != 0`.
    Runs in O((N + Q) * sqrt(N)) via Step-Size Bucketing + strided difference arrays.
    """
    arr = [x % mod for x in nums]
    n = len(arr)
    if n == 0:
        return arr

    b = max(1, math.isqrt(n))
    small_groups: list[list[tuple[int, int, int]]] = [[] for _ in range(b)]

    for l, r, k, v in queries:
        v %= mod
        if k < b:
            small_groups[k].append((l, r, v))
        else:
            for i in range(l, r + 1, k):
                arr[i] = (arr[i] * v) % mod

    diff = [1] * (n + b + 1)
    for k in range(1, b):
        if not small_groups[k]:
            continue
        for i in range(n + k + 1):
            diff[i] = 1
        for l, r, v in small_groups[k]:
            diff[l] = (diff[l] * v) % mod
            last = l + ((r - l) // k + 1) * k
            diff[last] = (diff[last] * pow(v, mod - 2, mod)) % mod
        for i in range(k, n):
            diff[i] = (diff[i] * diff[i - k]) % mod
        for i in range(n):
            arr[i] = (arr[i] * diff[i]) % mod

    return arr


def mo_distinct_count(
    arr: Sequence[int], queries: Sequence[tuple[int, int]]
) -> list[int]:
    """
    Answer offline 0-indexed inclusive range queries `[l, r]` returning the number of
    distinct values in `arr[l..r]` in O((N + Q) * sqrt(N)) via Mo's Algorithm.
    """
    n = len(arr)
    q = len(queries)
    if q == 0:
        return []

    # Coordinate-compress values to 0..m-1 so frequency array is a fast dense list
    comp_map: dict[int, int] = {}
    vals: list[int] = []
    for x in arr:
        cid = comp_map.get(x)
        if cid is None:
            cid = len(comp_map)
            comp_map[x] = cid
        vals.append(cid)

    b = max(1, int(n / max(1.0, math.sqrt(q))))
    indexed = [(l, r, i) for i, (l, r) in enumerate(queries)]
    # Serpentine odd/even block ordering cuts right-pointer movement roughly in half
    indexed.sort(key=lambda item: (item[0] // b, item[1] if (item[0] // b) % 2 == 0 else -item[1]))

    freq = [0] * len(comp_map)
    distinct = 0
    ans = [0] * q
    cur_l, cur_r = 0, -1

    for l, r, qi in indexed:
        # Always expand before shrinking so [cur_l, cur_r] never inverts
        while cur_l > l:
            cur_l -= 1
            v = vals[cur_l]
            if freq[v] == 0:
                distinct += 1
            freq[v] += 1
        while cur_r < r:
            cur_r += 1
            v = vals[cur_r]
            if freq[v] == 0:
                distinct += 1
            freq[v] += 1
        while cur_l < l:
            v = vals[cur_l]
            freq[v] -= 1
            if freq[v] == 0:
                distinct -= 1
            cur_l += 1
        while cur_r > r:
            v = vals[cur_r]
            freq[v] -= 1
            if freq[v] == 0:
                distinct -= 1
            cur_r -= 1
        ans[qi] = distinct

    return ans


if __name__ == "__main__":
    sq = SqrtBlockArray([1, 2, 3, 4, 5, 6])
    sq.range_add(1, 4, 10)
    assert sq.range_sum(0, 5) == 61
    assert mo_distinct_count([1, 1, 2, 1, 3], [(0, 4), (1, 3), (2, 4)]) == [3, 2, 3]
    print("Sqrt decomposition & Mo's smoke test passed.")
