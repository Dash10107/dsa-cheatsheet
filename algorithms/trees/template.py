"""
Iterative Tree Algorithms templates (0-indexed nodes 0..n-1).

Includes:
- `BinaryLiftingLCA`: Transposed up[j][node] table, flat-list BFS, bit_length() instant jumps
- `euler_tour`: Iterative DFS returning (tin, tout, order) with subtree(u) == [tin[u], tout[u]]
- `tree_diameter` & `max_distance_each_node`: Double-BFS diameter and all-nodes max distance
- `sum_of_distances_rerooting`: Iterative two-pass Rerooting DP (CSES Tree Distances II / LC 834)
- `distinct_colors_small_to_large`: Iterative Small-to-Large Merging (CSES Distinct Colors)
"""

from __future__ import annotations


class BinaryLiftingLCA:
    """
    O(N log N) build, O(log N) k-th ancestor, LCA, and tree distance queries.
    Uses transposed `up[j][node]` layout + flat-list BFS (stack-safe for N = 2e5).
    """

    def __init__(self, n: int, adj: list[list[int]], root: int = 0) -> None:
        self.n = n
        self.root = root
        self.log = max(1, n.bit_length())
        up = [[root] * n for _ in range(self.log)]
        up0 = up[0]
        depth = [0] * n
        visited = [False] * n
        visited[root] = True

        # Flat-list BFS (faster than deque; zero recursion)
        queue = [root]
        for u in queue:
            du = depth[u] + 1
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    up0[v] = u
                    depth[v] = du
                    queue.append(v)

        # Array-aliased binary lifting precomputation
        for j in range(1, self.log):
            prev = up[j - 1]
            curr = up[j]
            for i in range(n):
                curr[i] = prev[prev[i]]

        self.up = up
        self.depth = depth

    def kth_ancestor(self, u: int, k: int) -> int:
        """Return k-th ancestor of `u`, or -1 if k > depth[u]."""
        if k > self.depth[u]:
            return -1
        up = self.up
        while k:
            j = k.bit_length() - 1
            u = up[j][u]
            k ^= 1 << j
        return u

    def lca(self, u: int, v: int) -> int:
        """Return Lowest Common Ancestor of `u` and `v` in O(log N)."""
        depth = self.depth
        up = self.up
        if depth[u] < depth[v]:
            u, v = v, u
        diff = depth[u] - depth[v]
        while diff:
            j = diff.bit_length() - 1
            u = up[j][u]
            diff ^= 1 << j
        if u == v:
            return u
        for j in range(self.log - 1, -1, -1):
            up_j = up[j]
            if up_j[u] != up_j[v]:
                u = up_j[u]
                v = up_j[v]
        return up[0][u]

    def distance(self, u: int, v: int) -> int:
        """Return number of edges on the unique path between `u` and `v`."""
        w = self.lca(u, v)
        return self.depth[u] + self.depth[v] - 2 * self.depth[w]


def euler_tour(
    n: int, adj: list[list[int]], root: int = 0
) -> tuple[list[int], list[int], list[int]]:
    """
    Iterative Euler Tour flattening of a rooted tree.
    Returns `(tin, tout, order)` where `tin[u]` is 0-based entry index and
    the entire subtree of `u` occupies inclusive slice `order[tin[u] : tout[u] + 1]`.
    """
    tin = [0] * n
    tout = [0] * n
    order: list[int] = []
    parent = [-1] * n
    # Positive node = enter, bitwise ~node (< 0) = exit
    stack = [root]
    while stack:
        u = stack.pop()
        if u >= 0:
            tin[u] = len(order)
            order.append(u)
            stack.append(~u)
            p = parent[u]
            for v in adj[u]:
                if v != p:
                    parent[v] = u
                    stack.append(v)
        else:
            node = ~u
            tout[node] = len(order) - 1
    return tin, tout, order


def _bfs_distances(n: int, adj: list[list[int]], start: int) -> tuple[list[int], int]:
    dist = [-1] * n
    dist[start] = 0
    order = [start]
    farthest = start
    for u in order:
        du = dist[u]
        if du > dist[farthest]:
            farthest = u
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = du + 1
                order.append(v)
    return dist, farthest


def tree_diameter(n: int, adj: list[list[int]]) -> tuple[int, int, int]:
    """Return `(diameter, endpoint_a, endpoint_b)` in O(N) via double BFS."""
    if n <= 1:
        return 0, 0, 0
    _, a = _bfs_distances(n, adj, 0)
    dist_a, b = _bfs_distances(n, adj, a)
    return dist_a[b], a, b


def max_distance_each_node(n: int, adj: list[list[int]]) -> list[int]:
    """Return max distance from each node `u` to any other node in O(N) (CSES Tree Distances I)."""
    if n <= 1:
        return [0] * n
    _, a, b = tree_diameter(n, adj)
    da, _ = _bfs_distances(n, adj, a)
    db, _ = _bfs_distances(n, adj, b)
    return [da[i] if da[i] >= db[i] else db[i] for i in range(n)]


def sum_of_distances_rerooting(n: int, adj: list[list[int]], root: int = 0) -> list[int]:
    """
    Two-pass iterative Rerooting DP: returns `ans[u] = sum(dist(u, v) for all v)`.
    Solves CSES Tree Distances II / LeetCode 834 in O(N).
    """
    if n <= 1:
        return [0] * n
    parent = [-1] * n
    order = [root]
    for u in order:
        p = parent[u]
        for v in adj[u]:
            if v != p:
                parent[v] = u
                order.append(v)

    # Pass 1 (Bottom-Up): subtree sizes and subtree distance sums
    sub_size = [1] * n
    ans = [0] * n
    for u in reversed(order):
        p = parent[u]
        if p != -1:
            sub_size[p] += sub_size[u]
            ans[p] += ans[u] + sub_size[u]

    # Pass 2 (Top-Down): reroot from parent p to child v
    for u in order:
        p = parent[u]
        if p != -1:
            ans[u] = ans[p] + (n - 2 * sub_size[u])
    return ans


def distinct_colors_small_to_large(
    n: int, adj: list[list[int]], colors: list[int], root: int = 0
) -> list[int]:
    """
    Iterative Small-to-Large Merging (DSU on Tree) in O(N log N).
    Returns `ans[u]` = number of distinct colors in the subtree of `u` (CSES Distinct Colors).
    """
    parent = [-1] * n
    order = [root]
    for u in order:
        p = parent[u]
        for v in adj[u]:
            if v != p:
                parent[v] = u
                order.append(v)

    sets = [{c} for c in colors]
    ans = [0] * n
    for u in reversed(order):
        p = parent[u]
        ans[u] = len(sets[u])
        if p != -1:
            if len(sets[u]) > len(sets[p]):
                sets[p], sets[u] = sets[u], sets[p]
            sets[p].update(sets[u])
            sets[u].clear()
    return ans


if __name__ == "__main__":
    # Tree: 0-1, 0-2, 1-3, 1-4
    tree = [[1, 2], [0, 3, 4], [0], [1], [1]]
    lca = BinaryLiftingLCA(5, tree, 0)
    assert lca.lca(3, 4) == 1 and lca.distance(3, 2) == 3
    assert sum_of_distances_rerooting(5, tree) == [6, 5, 9, 8, 8]
    assert distinct_colors_small_to_large(5, tree, [1, 2, 1, 2, 3]) == [3, 2, 1, 1, 1]
    print("Tree algorithms smoke test passed.")
