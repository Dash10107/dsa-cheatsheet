"""
Sparse Table template for O(1) static idempotent range queries (min, max, gcd, &, |)
and O(log n) general associative queries.

0-indexed inclusive intervals [left, right].
Uses transposed table[k][i] layout with inner-list aliasing for fast Python/PyPy execution.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from typing import Generic, TypeVar

T = TypeVar("T")


class SparseTable(Generic[T]):
    """Generic Sparse Table over an immutable 0-indexed sequence."""

    def __init__(self, arr: Sequence[T], op: Callable[[T, T], T]) -> None:
        self.n = len(arr)
        self.op = op
        if self.n == 0:
            self.table: list[list[T]] = []
            return

        levels = self.n.bit_length()
        table: list[list[T]] = [list(arr)]
        for k in range(1, levels):
            prev = table[k - 1]
            half = 1 << (k - 1)
            limit = self.n - (1 << k) + 1
            curr = [op(prev[i], prev[i + half]) for i in range(limit)]
            table.append(curr)
        self.table = table

    def query(self, left: int, right: int) -> T:
        """
        O(1) range query on inclusive [left, right].
        Requires `op` to be idempotent (e.g. min, max, math.gcd, bitwise & / |).
        """
        if not (0 <= left <= right < self.n):
            raise IndexError(f"Invalid range [{left}, {right}] for n={self.n}")
        k = (right - left + 1).bit_length() - 1
        row = self.table[k]
        return self.op(row[left], row[right - (1 << k) + 1])

    def query_associative(self, left: int, right: int, identity: T) -> T:
        """
        O(log n) non-overlapping range query on inclusive [left, right].
        Works for any associative operation (including sum, xor, product).
        """
        if not (0 <= left <= right < self.n):
            raise IndexError(f"Invalid range [{left}, {right}] for n={self.n}")
        res = identity
        length = right - left + 1
        pos = left
        for k in range(len(self.table) - 1, -1, -1):
            step = 1 << k
            if length & step:
                res = self.op(res, self.table[k][pos])
                pos += step
        return res


if __name__ == "__main__":
    nums = [4, 2, 3, 7, 1, 5, 3, 3, 9, 6, 7, -1, 4]
    st_min = SparseTable(nums, min)
    st_gcd = SparseTable([12, 18, 24, 30, 45], math.gcd)
    assert st_min.query(0, 4) == 1
    assert st_min.query(5, 10) == 3
    assert st_min.query(11, 11) == -1
    assert st_gcd.query(0, 3) == 6
    assert st_gcd.query(2, 4) == 3
    print("SparseTable smoke test passed.")
