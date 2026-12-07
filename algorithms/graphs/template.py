"""
Core Graph Algorithms templates (0-indexed vertices 0..n-1).

Includes:
- `dijkstra`: single-source shortest path with path reconstruction (non-negative weights)
- `zero_one_bfs`: O(V + E) shortest path for 0/1 weighted graphs
- `bellman_ford_negative_cycle`: finds any negative-weight cycle (CSES Cycle Finding pattern)
- `floyd_warshall`: O(V^3) all-pairs shortest paths
- `topological_sort_kahn`: O(V + E) DAG topological order (returns None on cycle)
- `kruskal_mst`: O(E log E) Minimum Spanning Tree
- `tarjan_scc`: O(V + E) Strongly Connected Components (reverse topological order)
- `find_bridges_and_articulation_points`: O(V + E) handles parallel edges cleanly via edge IDs
"""

from __future__ import annotations

import heapq
from collections import deque

INF = 10**18


def dijkstra(
    n: int, adj: list[list[tuple[int, int]]], src: int
) -> tuple[list[int], list[int]]:
    """
    Single-source shortest paths on non-negative weighted graph.
    `adj[u]` contains `(v, weight)` pairs. Returns `(dist, parent)`.
    """
    dist = [INF] * n
    parent = [-1] * n
    dist[src] = 0
    pq: list[tuple[int, int]] = [(0, src)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, parent


def reconstruct_path(parent: list[int], target: int) -> list[int]:
    """Reconstruct path from source to `target` using parent array."""
    path: list[int] = []
    cur = target
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def zero_one_bfs(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[int]:
    """Shortest path in O(V + E) when all edge weights are 0 or 1."""
    dist = [INF] * n
    dist[src] = 0
    dq: deque[int] = deque([src])
    while dq:
        u = dq.popleft()
        du = dist[u]
        for v, w in adj[u]:
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return dist


def bellman_ford_negative_cycle(
    n: int, edges: list[tuple[int, int, int]]
) -> list[int] | None:
    """
    Detect and reconstruct a negative-weight cycle anywhere in a directed graph.
    `edges` is a list of `(u, v, w)`. Returns cycle vertex list `[v0, v1, ..., v0]` or None.
    """
    dist = [0] * n  # 0-init acts like a super-source reaching all components
    parent = [-1] * n
    last_relaxed = -1

    for _ in range(n):
        last_relaxed = -1
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                last_relaxed = v

    if last_relaxed == -1:
        return None

    # Walk n steps back to guarantee landing inside the negative cycle
    x = last_relaxed
    for _ in range(n):
        x = parent[x]

    cycle = [x]
    cur = parent[x]
    while cur != x:
        cycle.append(cur)
        cur = parent[cur]
    cycle.append(x)
    cycle.reverse()
    return cycle


def floyd_warshall(n: int, edges: list[tuple[int, int, int]]) -> list[list[int]]:
    """All-pairs shortest paths in O(V^3) on directed graph (keeps minimum parallel edge)."""
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w

    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def topological_sort_kahn(n: int, adj: list[list[int]]) -> list[int] | None:
    """Return a valid topological ordering of a DAG, or None if a cycle exists."""
    indeg = [0] * n
    for u in range(n):
        for v in adj[u]:
            indeg[v] += 1

    queue = [i for i in range(n) if indeg[i] == 0]
    order: list[int] = []
    for u in queue:
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return order if len(order) == n else None


def kruskal_mst(
    n: int, edges: list[tuple[int, int, int]]
) -> tuple[int, list[tuple[int, int, int]]] | None:
    """
    Minimum Spanning Tree via Kruskal's algorithm.
    `edges` is a list of `(u, v, weight)`. Returns `(total_weight, chosen_edges)` or None if disconnected.
    """
    if n <= 1:
        return 0, []
    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    chosen: list[tuple[int, int, int]] = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        chosen.append((u, v, w))
        if len(chosen) == n - 1:
            break
    return (total, chosen) if len(chosen) == n - 1 else None


def tarjan_scc(n: int, adj: list[list[int]]) -> list[list[int]]:
    """
    Iterative Tarjan's Strongly Connected Components in O(V + E).
    Returns list of SCCs in reverse topological order (sinks first).
    """
    disc = [-1] * n
    low = [0] * n
    on_stack = [False] * n
    st: list[int] = []
    sccs: list[list[int]] = []
    timer = 0

    for start in range(n):
        if disc[start] != -1:
            continue
        # Call stack frames: (node, next_edge_index)
        call_stack: list[tuple[int, int]] = [(start, 0)]
        disc[start] = low[start] = timer
        timer += 1
        st.append(start)
        on_stack[start] = True

        while call_stack:
            u, idx = call_stack[-1]
            if idx < len(adj[u]):
                call_stack[-1] = (u, idx + 1)
                v = adj[u][idx]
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
                    comp: list[int] = []
                    while True:
                        w = st.pop()
                        on_stack[w] = False
                        comp.append(w)
                        if w == u:
                            break
                    sccs.append(comp)
    return sccs


def find_bridges_and_articulation_points(
    n: int, edges: list[tuple[int, int]]
) -> tuple[list[tuple[int, int]], list[int]]:
    """
    Find all bridges (cut edges) and articulation points (cut vertices) in an undirected graph.
    Handles parallel edges accurately using edge IDs.
    """
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    disc = [-1] * n
    low = [0] * n
    is_ap = [False] * n
    bridges: list[tuple[int, int]] = []
    timer = 0

    for root in range(n):
        if disc[root] != -1:
            continue
        # Frame: (u, incoming_edge_id, edge_idx, dfs_children_count)
        stack: list[list[int]] = [[root, -1, 0, 0]]
        disc[root] = low[root] = timer
        timer += 1

        while stack:
            frame = stack[-1]
            u, pe, idx = frame[0], frame[1], frame[2]
            if idx < len(adj[u]):
                frame[2] = idx + 1
                v, eid = adj[u][idx]
                if eid == pe:
                    continue
                if disc[v] == -1:
                    frame[3] += 1
                    disc[v] = low[v] = timer
                    timer += 1
                    stack.append([v, eid, 0, 0])
                elif disc[v] < low[u]:
                    low[u] = disc[v]
            else:
                children = frame[3]
                stack.pop()
                if stack:
                    parent = stack[-1][0]
                    if low[u] < low[parent]:
                        low[parent] = low[u]
                    if low[u] > disc[parent]:
                        bridges.append((parent, u))
                    if stack[-1][1] != -1 and low[u] >= disc[parent]:
                        is_ap[parent] = True
                elif children > 1:
                    is_ap[u] = True

    return bridges, [i for i, flag in enumerate(is_ap) if flag]


if __name__ == "__main__":
    g = [[(1, 4), (2, 1)], [(3, 1)], [(1, 2), (3, 5)], []]
    d, p = dijkstra(4, g, 0)
    assert d == [0, 3, 1, 4] and reconstruct_path(p, 3) == [0, 2, 1, 3]
    print("Graph algorithms smoke test passed.")
