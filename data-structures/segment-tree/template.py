"""
Segment Tree templates (0-indexed inclusive ranges [left, right]).

Includes:
- `IterativeSegmentTree`: Bottom-up generic Monoid Segment Tree (safe for non-commutative merges)
- `LazySegmentTree`: Range Add + Range Assign + Range Sum / Min / Max with lazy propagation
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Generic, TypeVar

T = TypeVar("T")
INF = 10**18


class IterativeSegmentTree(Generic[T]):
    """
    Fast bottom-up Generic Monoid Segment Tree.
    Supports O(log n) point set and O(log n) inclusive range [left, right] query,
    preserving left-to-right merge order for non-commutative monoids.
    """

    def __init__(
        self,
        arr: Sequence[T],
        merge: Callable[[T, T], T],
        identity: T,
    ) -> None:
        self.n = len(arr)
        self.merge = merge
        self.identity = identity
        size = 1
        while size < self.n:
            size <<= 1
        self.size = size
        tree: list[T] = [identity] * (2 * size)
        tree[size : size + self.n] = arr
        for i in range(size - 1, 0, -1):
            tree[i] = merge(tree[i << 1], tree[(i << 1) | 1])
        self.tree = tree

    def update(self, idx: int, value: T) -> None:
        """Set 0-based index `idx` to `value`."""
        pos = idx + self.size
        tree = self.tree
        merge = self.merge
        tree[pos] = value
        pos >>= 1
        while pos:
            tree[pos] = merge(tree[pos << 1], tree[(pos << 1) | 1])
            pos >>= 1

    def query(self, left: int, right: int) -> T:
        """Return merged aggregate over 0-based inclusive [left, right]."""
        if left > right:
            return self.identity
        l_idx = left + self.size
        r_idx = right + self.size
        res_l = self.identity
        res_r = self.identity
        tree = self.tree
        merge = self.merge
        while l_idx <= r_idx:
            if l_idx & 1:
                res_l = merge(res_l, tree[l_idx])
                l_idx += 1
            if not (r_idx & 1):
                res_r = merge(tree[r_idx], res_r)
                r_idx -= 1
            l_idx >>= 1
            r_idx >>= 1
        return merge(res_l, res_r)


class LazySegmentTree:
    """
    Segment Tree with Lazy Propagation supporting:
    - range_add(l, r, delta)
    - range_assign(l, r, val)
    - range_sum(l, r), range_min(l, r), range_max(l, r)
    All intervals are 0-based inclusive [l, r].
    """

    def __init__(self, arr: Sequence[int]) -> None:
        self.n = len(arr)
        cap = max(1, 4 * self.n)
        self.sum_t = [0] * cap
        self.min_t = [INF] * cap
        self.max_t = [-INF] * cap
        self.lazy_add = [0] * cap
        self.lazy_set = [0] * cap
        self.has_set = [False] * cap
        if self.n > 0:
            self._build(1, 0, self.n - 1, arr)

    def _pull(self, node: int) -> None:
        lc, rc = node << 1, (node << 1) | 1
        self.sum_t[node] = self.sum_t[lc] + self.sum_t[rc]
        self.min_t[node] = min(self.min_t[lc], self.min_t[rc])
        self.max_t[node] = max(self.max_t[lc], self.max_t[rc])

    def _build(self, node: int, l: int, r: int, arr: Sequence[int]) -> None:
        if l == r:
            v = arr[l]
            self.sum_t[node] = v
            self.min_t[node] = v
            self.max_t[node] = v
            return
        mid = (l + r) >> 1
        self._build(node << 1, l, mid, arr)
        self._build((node << 1) | 1, mid + 1, r, arr)
        self._pull(node)

    def _apply_set(self, node: int, l: int, r: int, val: int) -> None:
        self.sum_t[node] = val * (r - l + 1)
        self.min_t[node] = val
        self.max_t[node] = val
        self.has_set[node] = True
        self.lazy_set[node] = val
        self.lazy_add[node] = 0

    def _apply_add(self, node: int, l: int, r: int, delta: int) -> None:
        self.sum_t[node] += delta * (r - l + 1)
        self.min_t[node] += delta
        self.max_t[node] += delta
        if self.has_set[node]:
            self.lazy_set[node] += delta
        else:
            self.lazy_add[node] += delta

    def _push(self, node: int, l: int, r: int) -> None:
        mid = (l + r) >> 1
        lc, rc = node << 1, (node << 1) | 1
        if self.has_set[node]:
            val = self.lazy_set[node]
            self._apply_set(lc, l, mid, val)
            self._apply_set(rc, mid + 1, r, val)
            self.has_set[node] = False
        if self.lazy_add[node] != 0:
            delta = self.lazy_add[node]
            self._apply_add(lc, l, mid, delta)
            self._apply_add(rc, mid + 1, r, delta)
            self.lazy_add[node] = 0

    def range_add(self, ql: int, qr: int, delta: int) -> None:
        if self.n == 0 or ql > qr:
            return
        self._update_add(1, 0, self.n - 1, ql, qr, delta)

    def _update_add(self, node: int, l: int, r: int, ql: int, qr: int, delta: int) -> None:
        if ql <= l and r <= qr:
            self._apply_add(node, l, r, delta)
            return
        self._push(node, l, r)
        mid = (l + r) >> 1
        if ql <= mid:
            self._update_add(node << 1, l, mid, ql, qr, delta)
        if qr > mid:
            self._update_add((node << 1) | 1, mid + 1, r, ql, qr, delta)
        self._pull(node)

    def range_assign(self, ql: int, qr: int, val: int) -> None:
        if self.n == 0 or ql > qr:
            return
        self._update_set(1, 0, self.n - 1, ql, qr, val)

    def _update_set(self, node: int, l: int, r: int, ql: int, qr: int, val: int) -> None:
        if ql <= l and r <= qr:
            self._apply_set(node, l, r, val)
            return
        self._push(node, l, r)
        mid = (l + r) >> 1
        if ql <= mid:
            self._update_set(node << 1, l, mid, ql, qr, val)
        if qr > mid:
            self._update_set((node << 1) | 1, mid + 1, r, ql, qr, val)
        self._pull(node)

    def range_sum(self, ql: int, qr: int) -> int:
        if self.n == 0 or ql > qr:
            return 0
        return self._query_sum(1, 0, self.n - 1, ql, qr)

    def _query_sum(self, node: int, l: int, r: int, ql: int, qr: int) -> int:
        if ql <= l and r <= qr:
            return self.sum_t[node]
        self._push(node, l, r)
        mid = (l + r) >> 1
        ans = 0
        if ql <= mid:
            ans += self._query_sum(node << 1, l, mid, ql, qr)
        if qr > mid:
            ans += self._query_sum((node << 1) | 1, mid + 1, r, ql, qr)
        return ans

    def range_min(self, ql: int, qr: int) -> int:
        if self.n == 0 or ql > qr:
            return INF
        return self._query_min(1, 0, self.n - 1, ql, qr)

    def _query_min(self, node: int, l: int, r: int, ql: int, qr: int) -> int:
        if ql <= l and r <= qr:
            return self.min_t[node]
        self._push(node, l, r)
        mid = (l + r) >> 1
        ans = INF
        if ql <= mid:
            ans = min(ans, self._query_min(node << 1, l, mid, ql, qr))
        if qr > mid:
            ans = min(ans, self._query_min((node << 1) | 1, mid + 1, r, ql, qr))
        return ans

    def range_max(self, ql: int, qr: int) -> int:
        if self.n == 0 or ql > qr:
            return -INF
        return self._query_max(1, 0, self.n - 1, ql, qr)

    def _query_max(self, node: int, l: int, r: int, ql: int, qr: int) -> int:
        if ql <= l and r <= qr:
            return self.max_t[node]
        self._push(node, l, r)
        mid = (l + r) >> 1
        ans = -INF
        if ql <= mid:
            ans = max(ans, self._query_max(node << 1, l, mid, ql, qr))
        if qr > mid:
            ans = max(ans, self._query_max((node << 1) | 1, mid + 1, r, ql, qr))
        return ans


if __name__ == "__main__":
    seg = IterativeSegmentTree([2, 1, 5, 3, 4], min, INF)
    assert seg.query(0, 4) == 1
    seg.update(1, 10)
    assert seg.query(0, 4) == 2

    lazy = LazySegmentTree([1, 2, 3, 4, 5])
    lazy.range_add(1, 3, 10)
    assert lazy.range_sum(0, 4) == 45
    lazy.range_assign(2, 4, 7)
    assert lazy.range_sum(0, 4) == 1 + 12 + 21
    print("SegmentTree suite smoke test passed.")
