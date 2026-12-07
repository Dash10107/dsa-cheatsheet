"""
Coordinate Compression utility for Fenwick Trees, Segment Trees, and DP on large values.

Maps arbitrary values (up to +/-10^18) into dense 0-indexed ranks [0 .. unique_count - 1]
in O(N log N) build and O(log N) query.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Iterable


class CoordinateCompressor:
    """0-indexed Coordinate Compression over any comparable values."""

    def __init__(self, values: Iterable[int]) -> None:
        self.sorted_vals: list[int] = sorted(set(values))
        self.index: dict[int, int] = {v: i for i, v in enumerate(self.sorted_vals)}

    def __len__(self) -> int:
        return len(self.sorted_vals)

    def rank(self, value: int) -> int:
        """Exact 0-based compressed ID of `value` (O(1) lookup)."""
        return self.index[value]

    def lower_bound(self, value: int) -> int:
        """Smallest 0-based ID whose original value is >= `value` (O(log U))."""
        return bisect_left(self.sorted_vals, value)

    def upper_bound(self, value: int) -> int:
        """Smallest 0-based ID whose original value is > `value` (O(log U))."""
        return bisect_right(self.sorted_vals, value)

    def original(self, compressed_id: int) -> int:
        """Recover original value from 0-based compressed ID (O(1))."""
        return self.sorted_vals[compressed_id]

    def compress_all(self, values: Iterable[int]) -> list[int]:
        idx = self.index
        return [idx[v] for v in values]


if __name__ == "__main__":
    cc = CoordinateCompressor([10**9, -5, 42, 10**9, 0])
    assert cc.compress_all([10**9, -5, 42, 0]) == [3, 0, 2, 1]
    assert cc.original(2) == 42
    assert cc.lower_bound(10) == 2
    print("CoordinateCompressor smoke test passed.")
