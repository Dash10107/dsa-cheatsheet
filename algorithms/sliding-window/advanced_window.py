"""
Advanced Sliding Window templates (CSES Sliding Window track + LeetCode 480 Hard).

Includes:
- `DualHeapMedianWindow`: O(N log K) lazy-deletion dual-heap computing BOTH:
  - Sliding Window Median (lower median for even k, or exact average)
  - Sliding Window Cost: min sum(|x - target|) to equalize every window (CSES Sliding Window Cost)
- `sliding_window_mex`: O(N log K) minimum excluded non-negative integer for every window of size k
"""

from __future__ import annotations

import heapq
from collections import defaultdict
from collections.abc import Sequence


class DualHeapMedianWindow:
    """
    Maintains a dynamic multiset supporting O(log N) add/remove and O(1) median & L1-cost queries.
    Invariant: `len(low) == len(high)` or `len(low) == len(high) + 1` (counting only active items).
    """

    def __init__(self) -> None:
        self.low: list[int] = []  # max-heap (negated values)
        self.high: list[int] = []  # min-heap
        self.delayed: dict[int, int] = defaultdict(int)
        self.low_size = 0
        self.high_size = 0
        self.low_sum = 0
        self.high_sum = 0

    def _prune_low(self) -> None:
        while self.low and self.delayed[-self.low[0]] > 0:
            v = -heapq.heappop(self.low)
            self.delayed[v] -= 1
            if self.delayed[v] == 0:
                del self.delayed[v]

    def _prune_high(self) -> None:
        while self.high and self.delayed[self.high[0]] > 0:
            v = heapq.heappop(self.high)
            self.delayed[v] -= 1
            if self.delayed[v] == 0:
                del self.delayed[v]

    def _rebalance(self) -> None:
        if self.low_size > self.high_size + 1:
            self._prune_low()
            v = -heapq.heappop(self.low)
            self.low_size -= 1
            self.low_sum -= v
            heapq.heappush(self.high, v)
            self.high_size += 1
            self.high_sum += v
            self._prune_low()
        elif self.low_size < self.high_size:
            self._prune_high()
            v = heapq.heappop(self.high)
            self.high_size -= 1
            self.high_sum -= v
            heapq.heappush(self.low, -v)
            self.low_size += 1
            self.low_sum += v
            self._prune_high()

    def add(self, val: int) -> None:
        self._prune_low()
        if not self.low or val <= -self.low[0]:
            heapq.heappush(self.low, -val)
            self.low_size += 1
            self.low_sum += val
        else:
            heapq.heappush(self.high, val)
            self.high_size += 1
            self.high_sum += val
        self._rebalance()

    def remove(self, val: int) -> None:
        self._prune_low()
        in_low = bool(self.low) and val <= -self.low[0]
        self.delayed[val] += 1
        if in_low:
            self.low_size -= 1
            self.low_sum -= val
            if val == -self.low[0]:
                self._prune_low()
        else:
            self.high_size -= 1
            self.high_sum -= val
            self._prune_high()
        self._rebalance()

    def lower_median(self) -> int:
        """Lower median (exact middle for odd size, left middle for even size — CSES convention)."""
        self._prune_low()
        return -self.low[0]

    def median_float(self) -> float:
        """Standard statistical median (average of two middle elements for even size — LC 480)."""
        self._prune_low()
        if self.low_size > self.high_size:
            return float(-self.low[0])
        self._prune_high()
        return (-self.low[0] + self.high[0]) / 2.0

    def min_l1_cost(self) -> int:
        """Minimum sum(|x - target|) over all elements in the window (achieved at median)."""
        med = self.lower_median()
        return (med * self.low_size - self.low_sum) + (self.high_sum - med * self.high_size)


def sliding_window_median_and_cost(
    nums: Sequence[int], k: int
) -> tuple[list[int], list[int]]:
    """Return `(lower_medians, min_l1_costs)` for every contiguous window of size `k`."""
    if k <= 0 or k > len(nums):
        return [], []
    win = DualHeapMedianWindow()
    medians: list[int] = []
    costs: list[int] = []
    for i, x in enumerate(nums):
        win.add(x)
        if i >= k:
            win.remove(nums[i - k])
        if i >= k - 1:
            medians.append(win.lower_median())
            costs.append(win.min_l1_cost())
    return medians, costs


def sliding_window_mex(nums: Sequence[int], k: int) -> list[int]:
    """
    Compute the MEX (smallest non-negative integer not present) for every window of size `k`
    in O(N log K). Values > k can never be the MEX of a k-element window.
    """
    n = len(nums)
    if k <= 0 or k > n:
        return []
    freq = [0] * (k + 1)
    missing_heap = list(range(k + 1))
    heapq.heapify(missing_heap)
    ans: list[int] = []

    for i, x in enumerate(nums):
        if 0 <= x <= k:
            freq[x] += 1
        if i >= k:
            old = nums[i - k]
            if 0 <= old <= k:
                freq[old] -= 1
                if freq[old] == 0:
                    heapq.heappush(missing_heap, old)
        if i >= k - 1:
            while freq[missing_heap[0]] > 0:
                heapq.heappop(missing_heap)
            ans.append(missing_heap[0])
    return ans


if __name__ == "__main__":
    meds, costs = sliding_window_median_and_cost([2, 4, 3, 5, 8, 1, 2, 1], 3)
    assert meds == [3, 4, 5, 5, 2, 1]
    assert costs == [2, 2, 5, 7, 7, 1]
    assert sliding_window_mex([0, 2, 1, 0, 3], 3) == [3, 3, 2]
    print("Advanced sliding window smoke test passed.")
