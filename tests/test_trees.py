"""Unit and randomized tests for Tree Algorithms (LCA, Euler Tour, Diameter, Rerooting, Small-to-Large)."""

from __future__ import annotations

import random

from tests._loader import load_module

trees = load_module("algorithms/trees/template.py")


def _random_tree(n: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    adj: list[list[int]] = [[] for _ in range(n)]
    for u in range(1, n):
        p = rng.randrange(u)
        adj[p].append(u)
        adj[u].append(p)
    return adj


def test_lca_and_distances_against_bfs() -> None:
    n = 35
    adj = _random_tree(n, seed=11)
    lca = trees.BinaryLiftingLCA(n, adj, root=0)

    # Verify all-pairs distances and k-th ancestors against BFS
    all_dist = [trees._bfs_distances(n, adj, u)[0] for u in range(n)]
    for u in range(n):
        for v in range(n):
            assert lca.distance(u, v) == all_dist[u][v]
        assert lca.kth_ancestor(u, 0) == u
        assert lca.kth_ancestor(u, lca.depth[u]) == 0
        assert lca.kth_ancestor(u, lca.depth[u] + 1) == -1


def test_euler_tour_and_small_to_large_on_random_tree() -> None:
    n = 30
    adj = _random_tree(n, seed=22)
    rng = random.Random(22)
    colors = [rng.randint(1, 8) for _ in range(n)]

    tin, tout, order = trees.euler_tour(n, adj, root=0)
    assert len(order) == n and set(order) == set(range(n))

    got = trees.distinct_colors_small_to_large(n, adj, colors, root=0)
    for u in range(n):
        subtree_nodes = order[tin[u] : tout[u] + 1]
        assert got[u] == len({colors[x] for x in subtree_nodes})


def test_diameter_and_rerooting_against_all_pairs_bfs() -> None:
    n = 25
    adj = _random_tree(n, seed=33)
    all_dist = [trees._bfs_distances(n, adj, u)[0] for u in range(n)]

    diam, a, b = trees.tree_diameter(n, adj)
    assert diam == max(max(row) for row in all_dist)
    assert all_dist[a][b] == diam

    assert trees.max_distance_each_node(n, adj) == [max(row) for row in all_dist]
    assert trees.sum_of_distances_rerooting(n, adj) == [sum(row) for row in all_dist]


def test_deep_line_tree_no_recursion_error() -> None:
    # 3000-node path graph exceeds default CPython recursion limit (~1000)
    n = 3000
    adj: list[list[int]] = [[] for _ in range(n)]
    for i in range(n - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)

    lca = trees.BinaryLiftingLCA(n, adj, root=0)
    assert lca.kth_ancestor(n - 1, 2500) == n - 1 - 2500
    tin, tout, _ = trees.euler_tour(n, adj, root=0)
    assert tout[0] - tin[0] + 1 == n
    assert trees.sum_of_distances_rerooting(n, adj)[0] == n * (n - 1) // 2
