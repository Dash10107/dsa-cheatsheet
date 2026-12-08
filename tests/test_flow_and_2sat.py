"""Unit and randomized tests for Dinic's Max Flow / Min Cut and 2-SAT."""

from __future__ import annotations

import random

from tests._loader import load_module

mod = load_module("algorithms/flow-and-2sat/template.py")


def test_dinic_max_flow_equals_min_cut() -> None:
    rng = random.Random(314)
    n = 12
    edges = []
    mf = mod.Dinic(n)
    for u in range(n - 1):
        for v in range(u + 1, n):
            if rng.random() < 0.45:
                cap = rng.randint(1, 20)
                edges.append((u, v, cap))
                mf.add_edge(u, v, cap)

    flow = mf.max_flow(0, n - 1)
    in_s = mf.min_cut_reachable(0)
    assert in_s[0] and not in_s[n - 1]

    # Max-Flow Min-Cut Theorem: sum of capacities of edges crossing from S to T == max flow
    cut_cap = sum(cap for u, v, cap in edges if in_s[u] and not in_s[v])
    assert flow == cut_cap


def test_dinic_bipartite_matching() -> None:
    # 3 left nodes (1..3), 3 right nodes (4..6), source=0, sink=7
    mf = mod.Dinic(8)
    for l in (1, 2, 3):
        mf.add_edge(0, l, 1)
    for r in (4, 5, 6):
        mf.add_edge(r, 7, 1)
    for u, v in [(1, 4), (1, 5), (2, 4), (3, 5), (3, 6)]:
        mf.add_edge(u, v, 1)
    assert mf.max_flow(0, 7) == 3


def test_two_sat_satisfiable_and_unsatisfiable() -> None:
    rng = random.Random(271)
    n = 20
    truth = [rng.choice([False, True]) for _ in range(n)]
    sat = mod.TwoSAT(n)
    clauses: list[tuple[int, bool, int, bool]] = []

    # Generate 60 random clauses all satisfied by `truth`
    for _ in range(60):
        x, y = rng.randrange(n), rng.randrange(n)
        vx = truth[x] if rng.random() < 0.7 else rng.choice([False, True])
        vy = truth[y] if vx != truth[x] else rng.choice([False, True])
        sat.add_clause(x, vx, y, vy)
        clauses.append((x, vx, y, vy))

    sol = sat.solve()
    assert sol is not None
    for x, vx, y, vy in clauses:
        assert (sol[x] == vx) or (sol[y] == vy)

    # Unsatisfiable instance: x == y, y != z, x == z
    unsat = mod.TwoSAT(3)
    unsat.add_xor(0, 1, equal=True)
    unsat.add_xor(1, 2, equal=False)
    unsat.add_xor(0, 2, equal=True)
    assert unsat.solve() is None


def test_dinic_long_chain_does_not_hit_the_recursion_limit() -> None:
    n = 10_000
    d = mod.Dinic(n)
    for i in range(n - 1):
        d.add_edge(i, i + 1, 5)
    assert d.max_flow(0, n - 1) == 5
    assert d.min_cut_reachable(0)[0]
