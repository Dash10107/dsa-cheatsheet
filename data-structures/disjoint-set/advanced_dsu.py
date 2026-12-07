"""
Advanced Disjoint Set (Union-Find) variants for competitive programming & hard interviews.

Includes:
- `WeightedDSU` (Potential Union-Find): maintains relative potentials `potential[v] - potential[u] == w`,
  detects contradictions in O(alpha(N)) (solves parity/bipartite DSU & difference constraints).
- `RollbackDSU`: undoable union-by-size DSU with `snapshot()` / `rollback()` in O(log N) per op
  (foundation for Offline Dynamic Connectivity / Divide & Conquer on Time).
"""

from __future__ import annotations


class WeightedDSU:
    """
    Potential / Weighted Union-Find.
    Invariant: `potential[x] = val[x] - val[parent[x]]`, so after path compression
    `diff(u, v)` returns `val[v] - val[u]` whenever `u` and `v` are in the same component.
    """

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.potential = [0] * n

    def find(self, x: int) -> tuple[int, int]:
        """Return `(root, val[x] - val[root])` with path compression."""
        if self.parent[x] == x:
            return x, 0
        root, p_pot = self.find(self.parent[x])
        self.parent[x] = root
        self.potential[x] += p_pot
        return root, self.potential[x]

    def unite(self, u: int, v: int, delta: int) -> bool:
        """
        Assert constraint `val[v] - val[u] == delta`.
        Returns True if consistent (whether newly merged or already implied), False on contradiction.
        """
        ru, pu = self.find(u)
        rv, pv = self.find(v)
        if ru == rv:
            return (pv - pu) == delta
        # Attach smaller component under larger component
        if self.size[ru] < self.size[rv]:
            # Need val[ru] - val[rv] = (val[v] - pv) - (val[u] - pu) flipped => pu + delta - pv
            self.parent[ru] = rv
            self.potential[ru] = pv - pu - delta
            self.size[rv] += self.size[ru]
        else:
            # Need val[rv] - val[ru] = pu + delta - pv
            self.parent[rv] = ru
            self.potential[rv] = pu + delta - pv
            self.size[ru] += self.size[rv]
        return True

    def diff(self, u: int, v: int) -> int | None:
        """Return `val[v] - val[u]` if connected, else None."""
        ru, pu = self.find(u)
        rv, pv = self.find(v)
        if ru != rv:
            return None
        return pv - pu


class RollbackDSU:
    """
    Undoable Disjoint Set Union (union-by-size WITHOUT path compression).
    Each `find` / `union` runs in O(log N) worst-case; `rollback` runs in O(1) per undone merge.
    """

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n
        self._history: list[tuple[int, int]] = []  # (child_root, parent_root)

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def union(self, u: int, v: int) -> bool:
        ru, rv = self.find(u), self.find(v)
        if ru == rv:
            return False
        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru
        self.parent[rv] = ru
        self.size[ru] += self.size[rv]
        self.components -= 1
        self._history.append((rv, ru))
        return True

    def snapshot(self) -> int:
        """Capture current state token for a future `rollback(snap)`."""
        return len(self._history)

    def rollback(self, snap: int) -> None:
        """Undo merges back to `snap`."""
        while len(self._history) > snap:
            child, par = self._history.pop()
            self.parent[child] = child
            self.size[par] -= self.size[child]
            self.components += 1


if __name__ == "__main__":
    wd = WeightedDSU(4)
    assert wd.unite(0, 1, 5) and wd.unite(1, 2, 3)
    assert wd.diff(0, 2) == 8
    assert not wd.unite(0, 2, 7)

    rd = RollbackDSU(4)
    rd.union(0, 1)
    snap = rd.snapshot()
    rd.union(1, 2)
    assert rd.components == 2
    rd.rollback(snap)
    assert rd.components == 3 and rd.find(0) != rd.find(2)
    print("Advanced DSU smoke test passed.")
