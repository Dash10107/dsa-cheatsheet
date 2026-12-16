"""
Dynamic (Sparse) Li Chao Tree for online min/max evaluation of linear functions y = m*x + b.

Supports arbitrary insertion order of lines (no monotonic slope or query requirement)
over a coordinate range [lo, hi] (default [-10^9, 10^9]) in O(log(hi - lo)) per operation
and O(N) space for N inserted lines.
"""

INF = 10**18


class _Node:
    __slots__ = ("m", "b", "left", "right")

    def __init__(self, m: int, b: int) -> None:
        self.m = m
        self.b = b
        self.left: _Node | None = None
        self.right: _Node | None = None


class LiChaoTree:
    """
    Sparse Li Chao Segment Tree over integer coordinates [lo, hi].

    - `minimize=True` (default): `query(x)` returns min(m * x + b), or `inf` if empty.
    - `minimize=False`: `query(x)` returns max(m * x + b), or `-inf` if empty.
    """

    def __init__(
        self,
        lo: int = -(10**9),
        hi: int = 10**9,
        minimize: bool = True,
        inf: int = INF,
    ) -> None:
        if lo > hi:
            raise ValueError(f"Invalid coordinate range [{lo}, {hi}]")
        self.lo = lo
        self.hi = hi
        self.minimize = minimize
        self.inf = inf
        self._root: _Node | None = None

    def _better(self, a: int, b: int) -> bool:
        return a < b if self.minimize else a > b

    def add_line(self, m: int, b: int) -> None:
        """Insert line y = m * x + b in O(log(hi - lo)) time and O(1) new nodes."""
        if self._root is None:
            self._root = _Node(m, b)
            return

        node = self._root
        l, r = self.lo, self.hi
        trail: list[tuple[_Node, int, int]] = []
        try:
            while True:
                mid = (l + r) >> 1
                if self._better(m * mid + b, node.m * mid + node.b):
                    trail.append((node, node.m, node.b))
                    node.m, m = m, node.m
                    node.b, b = b, node.b

                if l == r:
                    return

                if self._better(m * l + b, node.m * l + node.b):
                    if node.left is None:
                        node.left = _Node(m, b)
                        return
                    node = node.left
                    r = mid
                elif self._better(m * r + b, node.m * r + node.b):
                    if node.right is None:
                        node.right = _Node(m, b)
                        return
                    node = node.right
                    l = mid + 1
                else:
                    return
        except BaseException:
            for touched, old_m, old_b in reversed(trail):
                touched.m = old_m
                touched.b = old_b
            raise

    def query(self, x: int) -> int:
        """Return optimal (min or max) value of m * x + b at integer x in O(log(hi - lo))."""
        if not (self.lo <= x <= self.hi):
            raise ValueError(f"x={x} out of bounds [{self.lo}, {self.hi}]")
        node = self._root
        if node is None:
            return self.inf if self.minimize else -self.inf

        l, r = self.lo, self.hi
        res = node.m * x + node.b
        while node is not None:
            val = node.m * x + node.b
            if self._better(val, res):
                res = val
            if l == r:
                break
            mid = (l + r) >> 1
            if x <= mid:
                node = node.left
                r = mid
            else:
                node = node.right
                l = mid + 1
        return res


if __name__ == "__main__":
    lct_min = LiChaoTree(-100, 100, minimize=True)
    assert lct_min.query(0) == INF
    lct_min.add_line(2, 3)  # 2x + 3
    lct_min.add_line(-1, 5)  # -x + 5
    lct_min.add_line(0, 4)  # 4
    assert lct_min.query(-10) == -17
    assert lct_min.query(0) == 3
    assert lct_min.query(2) == 3
    assert lct_min.query(10) == -5

    lct_max = LiChaoTree(-100, 100, minimize=False)
    assert lct_max.query(0) == -INF
    lct_max.add_line(2, 3)
    lct_max.add_line(-1, 5)
    assert lct_max.query(-10) == 15
    assert lct_max.query(10) == 23
    print("LiChaoTree smoke test passed.")
