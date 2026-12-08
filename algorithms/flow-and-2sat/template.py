"""
Network Flow (Dinic's Max Flow / Min Cut) and 2-SAT templates.

Includes:
- `Dinic`: O(V^2 E) / O(E sqrt(V)) max flow with current-arc optimization + min-cut extraction
- `TwoSAT`: O(V + E) iterative Tarjan SCC 2-CNF boolean satisfiability solver
"""

from __future__ import annotations

from collections import deque

INF = 10**18


class Dinic:
    """
    Dinic's Maximum Flow & Minimum Cut (0-indexed vertices 0..n-1).
    Uses adjacency lists of `[to, rev_index, residual_cap]` with current-arc pointer `ptr`.
    """

    def __init__(self, n: int) -> None:
        self.n = n
        self.adj: list[list[list[int]]] = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int, cap: int) -> None:
        """Add directed edge u -> v with capacity `cap` (and 0-cap reverse residual edge)."""
        fwd = [v, len(self.adj[v]), cap]
        rev = [u, len(self.adj[u]), 0]
        self.adj[u].append(fwd)
        self.adj[v].append(rev)

    def _bfs_levels(self, s: int, t: int) -> list[int]:
        level = [-1] * self.n
        level[s] = 0
        q: deque[int] = deque([s])
        adj = self.adj
        while q:
            u = q.popleft()
            nu = level[u] + 1
            for v, _, cap in adj[u]:
                if cap > 0 and level[v] == -1:
                    level[v] = nu
                    q.append(v)
        return level

    def _dfs_push(
        self, s: int, t: int, pushed: int, level: list[int], ptr: list[int]
    ) -> int:
        """
        Push one augmenting path of the level graph from `s` to `t` (iterative, so a path
        of any length works without touching the recursion limit). Returns the pushed
        bottleneck, or 0 when no path is left.
        """
        if s == t or pushed == 0:
            return pushed
        adj = self.adj
        path: list[list[int]] = []  # edges used to reach the current vertex
        u = s
        while True:
            if u == t:
                bottleneck = min(pushed, min(edge[2] for edge in path))
                for edge in path:
                    edge[2] -= bottleneck
                    adj[edge[0]][edge[1]][2] += bottleneck
                return bottleneck
            adj_u = adj[u]
            advanced = False
            while ptr[u] < len(adj_u):
                edge = adj_u[ptr[u]]
                v, _, cap = edge
                if cap > 0 and level[v] == level[u] + 1:
                    path.append(edge)
                    u = v
                    advanced = True
                    break
                ptr[u] += 1
            if advanced:
                continue
            # dead end: retreat and skip the edge that led here
            if not path:
                return 0
            edge = path.pop()
            u = adj[edge[0]][edge[1]][0]
            ptr[u] += 1

    def max_flow(self, s: int, t: int) -> int:
        """Compute maximum flow from `s` to `t`."""
        total = 0
        while True:
            level = self._bfs_levels(s, t)
            if level[t] == -1:
                break
            ptr = [0] * self.n
            while True:
                pushed = self._dfs_push(s, t, INF, level, ptr)
                if pushed == 0:
                    break
                total += pushed
        return total

    def min_cut_reachable(self, s: int) -> list[bool]:
        """
        Call after `max_flow(s, t)`. Returns boolean array `in_s` where `in_s[u]` is True
        iff `u` is reachable from `s` in the residual graph (defines the S-side of a min cut).
        """
        visited = [False] * self.n
        visited[s] = True
        stack = [s]
        while stack:
            u = stack.pop()
            for v, _, cap in self.adj[u]:
                if cap > 0 and not visited[v]:
                    visited[v] = True
                    stack.append(v)
        return visited


class TwoSAT:
    """
    O(N + M) 2-SAT solver using iterative Tarjan's SCC (no recursion overflow).
    Literal encoding: variable `x` (0..n-1) has False -> `2*x`, True -> `2*x + 1`.
    """

    def __init__(self, n: int) -> None:
        self.n = n
        self.adj: list[list[int]] = [[] for _ in range(2 * n)]

    @staticmethod
    def _lit(x: int, val: bool) -> int:
        return (x << 1) | (1 if val else 0)

    def add_clause(self, x: int, vx: bool, y: int, vy: bool) -> None:
        """Add clause `(x == vx) OR (y == vy)`."""
        lx = self._lit(x, vx)
        ly = self._lit(y, vy)
        self.adj[lx ^ 1].append(ly)
        self.adj[ly ^ 1].append(lx)

    def add_implication(self, x: int, vx: bool, y: int, vy: bool) -> None:
        """Add constraint `(x == vx) => (y == vy)`."""
        self.add_clause(x, not vx, y, vy)

    def set_value(self, x: int, val: bool) -> None:
        """Force variable `x` to equal `val`."""
        self.add_clause(x, val, x, val)

    def add_xor(self, x: int, y: int, equal: bool = False) -> None:
        """If equal=False: `x != y`. If equal=True: `x == y`."""
        if equal:
            self.add_clause(x, True, y, False)
            self.add_clause(x, False, y, True)
        else:
            self.add_clause(x, True, y, True)
            self.add_clause(x, False, y, False)

    def solve(self) -> list[bool] | None:
        """Return a satisfying boolean assignment `[val_0, ..., val_{n-1}]`, or None if UNSAT."""
        m = 2 * self.n
        disc = [-1] * m
        low = [0] * m
        comp = [-1] * m
        on_stack = [False] * m
        st: list[int] = []
        timer = 0
        comp_cnt = 0

        for start in range(m):
            if disc[start] != -1:
                continue
            call_stack: list[tuple[int, int]] = [(start, 0)]
            disc[start] = low[start] = timer
            timer += 1
            st.append(start)
            on_stack[start] = True

            while call_stack:
                u, idx = call_stack[-1]
                if idx < len(self.adj[u]):
                    call_stack[-1] = (u, idx + 1)
                    v = self.adj[u][idx]
                    if disc[v] == -1:
                        disc[v] = low[v] = timer
                        timer += 1
                        st.append(v)
                        on_stack[v] = True
                        call_stack.append((v, 0))
                    elif on_stack[v] and disc[v] < low[u]:
                        low[u] = disc[v]
                else:
                    call_stack.pop()
                    if call_stack:
                        parent = call_stack[-1][0]
                        if low[u] < low[parent]:
                            low[parent] = low[u]
                    if low[u] == disc[u]:
                        while True:
                            w = st.pop()
                            on_stack[w] = False
                            comp[w] = comp_cnt
                            if w == u:
                                break
                        comp_cnt += 1

        assignment = [False] * self.n
        for x in range(self.n):
            if comp[2 * x] == comp[2 * x + 1]:
                return None
            # Tarjan emits reverse topological order: smaller comp ID is closer to sink -> True
            assignment[x] = comp[2 * x + 1] < comp[2 * x]
        return assignment


if __name__ == "__main__":
    mf = Dinic(4)
    mf.add_edge(0, 1, 3)
    mf.add_edge(0, 2, 2)
    mf.add_edge(1, 2, 1)
    mf.add_edge(1, 3, 2)
    mf.add_edge(2, 3, 3)
    assert mf.max_flow(0, 3) == 5

    sat = TwoSAT(3)
    sat.add_clause(0, True, 1, True)
    sat.add_clause(1, False, 2, True)
    sat.set_value(0, False)
    ans = sat.solve()
    assert ans == [False, True, True]
    print("Dinic & TwoSAT smoke test passed.")
