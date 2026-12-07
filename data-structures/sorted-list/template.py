"""
Self-contained pure-Python SortedList (sqrt-bucketed order-statistic multiset).

Designed for Codeforces / CSES / AtCoder where `sortedcontainers` is unavailable.
Maintains a parallel `_maxes` list so bucket lookup is C-level `bisect_left`.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Iterable, Iterator


class SortedList:
    """Zero-dependency SortedList supporting add, discard, bisect, indexing, and pop."""

    def __init__(self, iterable: Iterable[int] = (), load: int = 200) -> None:
        self._load = load
        self._lists: list[list[int]] = []
        self._maxes: list[int] = []
        self._size = 0
        vals = sorted(iterable)
        if vals:
            self._size = len(vals)
            self._lists = [vals[i : i + load] for i in range(0, len(vals), load)]
            self._maxes = [blk[-1] for blk in self._lists]

    def _expand(self, idx: int) -> None:
        blk = self._lists[idx]
        if len(blk) > (self._load << 1):
            half = blk[self._load :]
            del blk[self._load :]
            self._maxes[idx] = blk[-1]
            self._lists.insert(idx + 1, half)
            self._maxes.insert(idx + 1, half[-1])

    def add(self, value: int) -> None:
        """Insert `value` keeping sorted order."""
        if not self._lists:
            self._lists.append([value])
            self._maxes.append(value)
        else:
            idx = bisect_left(self._maxes, value)
            if idx == len(self._lists):
                idx -= 1
                self._lists[idx].append(value)
                self._maxes[idx] = value
            else:
                blk = self._lists[idx]
                pos = bisect_right(blk, value)
                blk.insert(pos, value)
            self._expand(idx)
        self._size += 1

    def discard(self, value: int) -> bool:
        """Remove one occurrence of `value` if present. Returns True if removed."""
        if not self._lists:
            return False
        idx = bisect_left(self._maxes, value)
        if idx == len(self._lists):
            return False
        blk = self._lists[idx]
        pos = bisect_left(blk, value)
        if pos == len(blk) or blk[pos] != value:
            return False
        blk.pop(pos)
        self._size -= 1
        if not blk:
            self._lists.pop(idx)
            self._maxes.pop(idx)
        else:
            self._maxes[idx] = blk[-1]
        return True

    def remove(self, value: int) -> None:
        if not self.discard(value):
            raise ValueError(f"{value!r} not in SortedList")

    def bisect_left(self, value: int) -> int:
        """Number of elements strictly less than `value`."""
        idx = bisect_left(self._maxes, value)
        if idx == len(self._lists):
            return self._size
        offset = sum(len(self._lists[i]) for i in range(idx))
        return offset + bisect_left(self._lists[idx], value)

    def bisect_right(self, value: int) -> int:
        """Number of elements less than or equal to `value`."""
        idx = bisect_right(self._maxes, value)
        if idx == len(self._lists):
            return self._size
        offset = sum(len(self._lists[i]) for i in range(idx))
        return offset + bisect_right(self._lists[idx], value)

    def count(self, value: int) -> int:
        return self.bisect_right(value) - self.bisect_left(value)

    def pop(self, index: int = -1) -> int:
        if index < 0:
            index += self._size
        if not (0 <= index < self._size):
            raise IndexError("pop index out of range")
        for idx, blk in enumerate(self._lists):
            if index < len(blk):
                val = blk.pop(index)
                self._size -= 1
                if not blk:
                    self._lists.pop(idx)
                    self._maxes.pop(idx)
                else:
                    self._maxes[idx] = blk[-1]
                return val
            index -= len(blk)
        raise IndexError("pop index out of range")

    def __getitem__(self, index: int) -> int:
        if index < 0:
            index += self._size
        if not (0 <= index < self._size):
            raise IndexError("SortedList index out of range")
        for blk in self._lists:
            if index < len(blk):
                return blk[index]
            index -= len(blk)
        raise IndexError("SortedList index out of range")

    def __contains__(self, value: int) -> bool:
        if not self._lists:
            return False
        idx = bisect_left(self._maxes, value)
        if idx == len(self._lists):
            return False
        blk = self._lists[idx]
        pos = bisect_left(blk, value)
        return pos < len(blk) and blk[pos] == value

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[int]:
        for blk in self._lists:
            yield from blk


if __name__ == "__main__":
    sl = SortedList([5, 1, 3, 3, 2])
    sl.add(4)
    assert list(sl) == [1, 2, 3, 3, 4, 5]
    assert sl[2] == 3 and sl.bisect_left(3) == 2 and sl.bisect_right(3) == 4
    assert sl.discard(3) and sl.count(3) == 1
    assert sl.pop(0) == 1 and sl.pop() == 5
    print("SortedList smoke test passed.")
