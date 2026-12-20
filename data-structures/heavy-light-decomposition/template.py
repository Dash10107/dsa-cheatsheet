"""
100% Iterative Heavy-Light Decomposition (HLD) for 0-indexed trees (nodes 0..n-1).

Decomposes any tree path (u, v) into O(log N) contiguous, 0-indexed inclusive
intervals [l, r] on a flat base array of length N, and maps any subtree(u)
to a single contiguous inclusive interval [l, r] = [pos[u], pos[u] + size[u] - 1].

Zero recursion: safe for degenerate path trees up to N = 2e5 in Python/PyPy.
"""


class HLD:
    """
    Iterative Heavy-Light Decomposition on a 0-indexed tree.

    Attributes:
        n: Number of vertices.
        root: Root vertex (default 0).
        parent: parent[u] (-1 for root).
        depth: depth[u] from root (depth[root] == 0).
        size: Subtree size of u.
        heavy: Heavy child of u (-1 if leaf).
        head: Top vertex of the heavy chain containing u.
        pos: 0-indexed position of u in the flat HLD base array.
    """

    def __init__(self, n: int, adj: list[list[int]], root: int = 0) -> None:
        if n <= 0:
            raise ValueError(f"n must be positive, got {n}")
        if not (0 <= root < n):
            raise ValueError(f"root={root} out of range [0, {n})")
        if len(adj) != n:
            raise ValueError(f"adj length {len(adj)} does not match n={n}")

        self.n = n
        self.root = root

        parent = [-1] * n
        depth = [0] * n
        visited = [False] * n
        visited[root] = True
        order = [root]

        # Pass 1a: Flat-list BFS to establish parent, depth, and topological order.
        for u in order:
            du = depth[u] + 1
            for v in adj[u]:
                if not (0 <= v < n):
                    raise ValueError(f"edge endpoint {v} out of range [0, {n})")
                if not visited[v]:
                    visited[v] = True
                    parent[v] = u
                    depth[v] = du
                    order.append(v)

        if len(order) != n:
            raise ValueError(f"graph is disconnected: reached {len(order)} of {n} vertices")

        # Pass 1b: Reverse topological order for subtree sizes and heavy children.
        size = [1] * n
        heavy = [-1] * n
        for u in reversed(order):
            p = parent[u]
            if p != -1:
                size[p] += size[u]
                if heavy[p] == -1 or size[u] > size[heavy[p]]:
                    heavy[p] = u

        # Pass 2: Iterative DFS visiting heavy child first so chains and subtrees are contiguous.
        head = [0] * n
        pos = [0] * n
        timer = 0
        stack: list[tuple[int, int]] = [(root, root)]
        while stack:
            u, h = stack.pop()
            head[u] = h
            pos[u] = timer
            timer += 1

            hu = heavy[u]
            for v in adj[u]:
                if parent[v] == u and v != hu:
                    stack.append((v, v))
            if hu != -1:
                stack.append((hu, h))

        self.parent = parent
        self.depth = depth
        self.size = size
        self.heavy = heavy
        self.head = head
        self.pos = pos

    def _validate_node(self, u: int) -> None:
        if not (0 <= u < self.n):
            raise ValueError(f"vertex {u} out of range [0, {self.n})")

    def lca(self, u: int, v: int) -> int:
        """Return the Lowest Common Ancestor of u and v in O(log N) time."""
        self._validate_node(u)
        self._validate_node(v)
        head = self.head
        depth = self.depth
        parent = self.parent
        while head[u] != head[v]:
            if depth[head[u]] < depth[head[v]]:
                u, v = v, u
            u = parent[head[u]]
        return u if depth[u] < depth[v] else v

    def path_ranges(self, u: int, v: int, is_edge: bool = False) -> list[tuple[int, int]]:
        """
        Decompose the path between u and v into O(log N) 0-indexed inclusive
        intervals [l, r] on the HLD base array.

        - `is_edge=False` (default): covers all vertices on the u-v path (including LCA).
        - `is_edge=True`: covers all edges on the u-v path, where each edge (parent[x], x)
          is stored at base-array index `pos[x]`. Returns `[]` when `u == v`.
        """
        self._validate_node(u)
        self._validate_node(v)
        head = self.head
        depth = self.depth
        parent = self.parent
        pos = self.pos
        ranges: list[tuple[int, int]] = []

        while head[u] != head[v]:
            if depth[head[u]] < depth[head[v]]:
                u, v = v, u
            ranges.append((pos[head[u]], pos[u]))
            u = parent[head[u]]

        if depth[u] > depth[v]:
            u, v = v, u

        if not is_edge:
            ranges.append((pos[u], pos[v]))
        elif u != v:
            ranges.append((pos[u] + 1, pos[v]))

        return ranges

    def subtree_range(self, u: int) -> tuple[int, int]:
        """
        Return the 0-indexed inclusive interval [l, r] for u's subtree.

        For edge-weighted trees (where edge (parent[x], x) lives at pos[x]),
        query [l + 1, r] instead (empty when l == r).
        """
        self._validate_node(u)
        l = self.pos[u]
        return (l, l + self.size[u] - 1)


if __name__ == "__main__":
    # Tree:
    #       0
    #      / \
    #     1   2
    #    / \   \
    #   3   4   5
    adj_list: list[list[int]] = [
        [1, 2],
        [0, 3, 4],
        [0, 5],
        [1],
        [1],
        [2],
    ]
    hld = HLD(6, adj_list, root=0)
    assert hld.lca(3, 4) == 1
    assert hld.lca(3, 5) == 0
    assert hld.lca(4, 1) == 1

    # Verify path_ranges covers the exact vertices on path(3, 5) = {3, 1, 0, 2, 5}
    covered = set()
    for l, r in hld.path_ranges(3, 5):
        covered.update(range(l, r + 1))
    assert covered == {hld.pos[x] for x in (3, 1, 0, 2, 5)}

    # Verify edge-mode excludes LCA (0) and covers {3, 1, 2, 5}
    covered_edges = set()
    for l, r in hld.path_ranges(3, 5, is_edge=True):
        covered_edges.update(range(l, r + 1))
    assert covered_edges == {hld.pos[x] for x in (3, 1, 2, 5)}
    assert hld.path_ranges(4, 4, is_edge=True) == []

    # Verify subtree_range(1) covers {1, 3, 4}
    sl, sr = hld.subtree_range(1)
    assert set(range(sl, sr + 1)) == {hld.pos[1], hld.pos[3], hld.pos[4]}
    print("HLD smoke test passed.")
