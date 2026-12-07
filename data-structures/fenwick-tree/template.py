"""
Fenwick Tree (Binary Indexed Tree) templates.

All classes expose a 0-indexed external API with inclusive [left, right] ranges
and manage 1-based BIT indexing internally.

Includes:
- `FenwickTree`: O(n) build, O(log n) point add / range sum / binary-lifting lower_bound (k-th)
- `RangeFenwick`: Dual-BIT supporting O(log n) range add AND O(log n) range sum
- `XorFenwick`: BIT supporting O(log n) point XOR or range XOR updates (ideal with Euler Tour)
"""

from __future__ import annotations

from collections.abc import Sequence


class FenwickTree:
    """0-indexed externally, 1-indexed internally. Point add + range sum + k-th search."""

    def __init__(self, n: int) -> None:
        self.n = n
        self.tree = [0] * (n + 1)

    @classmethod
    def from_array(cls, arr: Sequence[int]) -> FenwickTree:
        """Build a Fenwick Tree in O(n) time."""
        n = len(arr)
        bit = cls(n)
        tree = bit.tree
        for i, v in enumerate(arr, start=1):
            tree[i] += v
            parent = i + (i & -i)
            if parent <= n:
                tree[parent] += tree[i]
        return bit

    def add(self, idx: int, delta: int) -> None:
        """Add `delta` to 0-based index `idx`."""
        i = idx + 1
        n = self.n
        tree = self.tree
        while i <= n:
            tree[i] += delta
            i += i & -i

    def prefix_sum(self, idx: int) -> int:
        """Return sum of 0-based inclusive range [0, idx]."""
        if idx < 0:
            return 0
        i = idx + 1
        total = 0
        tree = self.tree
        while i > 0:
            total += tree[i]
            i -= i & -i
        return total

    def range_sum(self, left: int, right: int) -> int:
        """Return sum of 0-based inclusive range [left, right]."""
        if left > right:
            return 0
        return self.prefix_sum(right) - self.prefix_sum(left - 1)

    def lower_bound(self, target: int) -> int:
        """
        Smallest 0-based index `i` such that prefix_sum(i) >= target (requires all values >= 0).
        Returns `n` if total sum < target. For 1-indexed k-th smallest, pass target = k.
        """
        if target <= 0:
            return 0
        pos = 0
        acc = 0
        step = 1 << (self.n.bit_length() - 1) if self.n > 0 else 0
        tree = self.tree
        while step > 0:
            nxt = pos + step
            if nxt <= self.n and acc + tree[nxt] < target:
                acc += tree[nxt]
                pos = nxt
            step >>= 1
        return pos  # 0-based index (since `pos` is 1-based count strictly < target)


class RangeFenwick:
    """
    Dual-BIT supporting O(log n) range_add and O(log n) range_sum.
    0-indexed externally, 1-indexed internally.
    """

    def __init__(self, n: int) -> None:
        self.n = n
        self.tree1 = [0] * (n + 2)
        self.tree2 = [0] * (n + 2)

    def _add(self, idx: int, v1: int, v2: int) -> None:
        n = self.n
        t1, t2 = self.tree1, self.tree2
        while idx <= n:
            t1[idx] += v1
            t2[idx] += v2
            idx += idx & -idx

    def range_add(self, left: int, right: int, val: int) -> None:
        """Add `val` to all elements in 0-based inclusive range [left, right]."""
        if left > right:
            return
        l_idx, r_idx = left + 1, right + 1
        self._add(l_idx, val, val * (l_idx - 1))
        self._add(r_idx + 1, -val, -val * r_idx)

    def point_add(self, idx: int, val: int) -> None:
        """Add `val` to single 0-based index `idx`."""
        self.range_add(idx, idx, val)

    def prefix_sum(self, idx: int) -> int:
        """Return sum of 0-based inclusive range [0, idx]."""
        if idx < 0:
            return 0
        k = idx + 1
        s1 = s2 = 0
        curr = k
        t1, t2 = self.tree1, self.tree2
        while curr > 0:
            s1 += t1[curr]
            s2 += t2[curr]
            curr -= curr & -curr
        return s1 * k - s2

    def range_sum(self, left: int, right: int) -> int:
        """Return sum of 0-based inclusive range [left, right]."""
        if left > right:
            return 0
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


class XorFenwick:
    """
    0-indexed XOR Fenwick Tree.
    Supports:
    - Point XOR + prefix/range XOR query, OR
    - Range XOR update (`range_xor`) + point query (`prefix_xor`), e.g. with Euler Tour.
    """

    def __init__(self, n: int) -> None:
        self.n = n
        self.tree = [0] * (n + 2)

    def xor_at(self, idx: int, val: int) -> None:
        i = idx + 1
        n = self.n
        tree = self.tree
        while i <= n:
            tree[i] ^= val
            i += i & -i

    def range_xor(self, left: int, right: int, val: int) -> None:
        """Difference-XOR update on inclusive [left, right]; read point value via prefix_xor(i)."""
        if left > right:
            return
        self.xor_at(left, val)
        if right + 1 < self.n:
            self.xor_at(right + 1, val)

    def prefix_xor(self, idx: int) -> int:
        if idx < 0:
            return 0
        i = idx + 1
        res = 0
        tree = self.tree
        while i > 0:
            res ^= tree[i]
            i -= i & -i
        return res

    def range_xor_query(self, left: int, right: int) -> int:
        """Range XOR on [left, right] when using point updates (`xor_at`)."""
        if left > right:
            return 0
        return self.prefix_xor(right) ^ self.prefix_xor(left - 1)


if __name__ == "__main__":
    bit = FenwickTree.from_array([1, 2, 3, 4, 5])
    assert bit.range_sum(1, 3) == 9
    assert bit.lower_bound(6) == 2  # prefix sums: 1, 3, 6, 10, 15

    rbit = RangeFenwick(6)
    rbit.range_add(1, 4, 3)
    rbit.range_add(2, 5, -1)
    assert rbit.range_sum(0, 5) == 8

    xbit = XorFenwick(5)
    xbit.range_xor(1, 3, 7)
    assert xbit.prefix_xor(2) == 7 and xbit.prefix_xor(4) == 0
    print("FenwickTree suite smoke test passed.")
