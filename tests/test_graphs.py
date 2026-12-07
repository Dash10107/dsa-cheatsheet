"""Unit tests for graph algorithms (Dijkstra, 0-1 BFS, Bellman-Ford, Floyd, Topo, MST, SCC, Bridges)."""

from __future__ import annotations

from tests._loader import load_module

g = load_module("algorithms/graphs/template.py")


def test_dijkstra_and_01_bfs_and_floyd() -> None:
    adj = [[(1, 4), (2, 1)], [(3, 1)], [(1, 2), (3, 5)], []]
    dist, parent = g.dijkstra(4, adj, 0)
    assert dist == [0, 3, 1, 4]
    assert g.reconstruct_path(parent, 3) == [0, 2, 1, 3]

    adj01 = [[(1, 0), (2, 1)], [(3, 1)], [(3, 0)], []]
    assert g.zero_one_bfs(4, adj01, 0) == [0, 0, 1, 1]

    fw = g.floyd_warshall(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1)])
    assert fw[0][3] == 4
    assert fw[2][3] == 3


def test_bellman_ford_negative_cycle() -> None:
    # Cycle 1 -> 2 -> 3 -> 1 with total weight -1, plus tail 0 -> 1
    edges = [(0, 1, 5), (1, 2, 2), (2, 3, -5), (3, 1, 2)]
    cyc = g.bellman_ford_negative_cycle(4, edges)
    assert cyc is not None
    assert cyc[0] == cyc[-1]
    edge_w = {(u, v): w for u, v, w in edges}
    weight_sum = sum(edge_w[(cyc[i], cyc[i + 1])] for i in range(len(cyc) - 1))
    assert weight_sum < 0

    assert g.bellman_ford_negative_cycle(3, [(0, 1, 1), (1, 2, 2), (2, 0, 3)]) is None


def test_topo_sort_and_kruskal() -> None:
    order = g.topological_sort_kahn(4, [[1, 2], [3], [3], []])
    assert order is not None
    pos = {v: i for i, v in enumerate(order)}
    assert pos[0] < pos[1] < pos[3] and pos[0] < pos[2] < pos[3]
    assert g.topological_sort_kahn(2, [[1], [0]]) is None

    mst = g.kruskal_mst(4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 10), (0, 2, 4)])
    assert mst is not None and mst[0] == 6 and len(mst[1]) == 3
    assert g.kruskal_mst(3, [(0, 1, 1)]) is None


def test_tarjan_scc_and_bridges_with_parallel_edges() -> None:
    sccs = g.tarjan_scc(5, [[1], [2], [0, 3], [4], [3]])
    sizes = sorted(len(c) for c in sccs)
    assert sizes == [2, 3]

    # Parallel edge between 1 and 3 means (1, 3) is NOT a bridge; only (3, 4) is!
    edges = [(0, 1), (1, 2), (2, 0), (1, 3), (1, 3), (3, 4)]
    bridges, aps = g.find_bridges_and_articulation_points(5, edges)
    assert [tuple(sorted(b)) for b in bridges] == [(3, 4)]
    assert sorted(aps) == [1, 3]
