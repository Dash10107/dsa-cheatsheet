# Network Flow (Dinic's Max Flow / Min Cut) & 2-SAT

Two classic competitive programming & ICPC capstones: **Dinic's Algorithm** for maximum flow, minimum cut, and maximum bipartite matching, and **2-SAT** for linear-time boolean constraint satisfaction via Tarjan's SCC.

## When to Use (Recognition Signals)

| Problem Clue | Algorithm | Time Complexity |
| :--- | :--- | :--- |
| Max flow, min $s$-$t$ cut, edge-disjoint paths, project selection (closure) | **Dinic's Algorithm** | $O(V^2 E)$ general; $O(E \sqrt{V})$ unit networks |
| Maximum bipartite matching / minimum vertex cover on bipartite graph | **Dinic's Algorithm** (source → left → right → sink, cap 1) | $O(E \sqrt{V})$ |
| Assign boolean values to $N$ variables satisfying pairwise clauses $(a \lor b)$, $(a \Rightarrow b)$, $(a \oplus b)$ | **2-SAT (Implication Graph + Tarjan SCC)** | $O(N + M)$ |

## Common Pitfalls & Edge Cases

- **Current-arc optimization (`ptr[u]`):** Without advancing `ptr[u]` past saturated/dead edges inside each blocking-flow DFS phase, Dinic degrades from $O(V^2 E)$ to exponential worst-case!
- **Min-Cut extraction:** After `max_flow(s, t)` terminates, every vertex reachable from `s` via edges with residual capacity `cap > 0` forms the $S$-side of a minimum $s$-$t$ cut (`min_cut_reachable(s)`). Original edges crossing from $S$ to $T$ are the cut edges.
- **2-SAT topological order:** Tarjan's SCC emits components in **reverse** topological order (`comp_id` is smaller for sink SCCs!). Therefore set `x = True` iff `comp_id[2*x + 1] < comp_id[2*x]` (i.e., the `True` literal comes *later* in topological order, closer to sinks).
- **Forcing a single variable `x = True` in 2-SAT:** Add the clause `(x OR x)` (equivalently, `¬x => x`).

## Templates

- **Python:** [`template.py`](./template.py) (`Dinic` + iterative-SCC `TwoSAT`)
- **C++20:** [`template.cpp`](./template.cpp) (`Dinic` + `TwoSAT`)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Network Flow & Bipartite Matching
- [CSES — Download Speed](https://cses.fi/problemset/task/1694) (Max Flow)
- [CSES — Police Chase](https://cses.fi/problemset/task/1695) (Min Cut edge reconstruction)
- [CSES — School Dance](https://cses.fi/problemset/task/1696) (Maximum Bipartite Matching)
- [CSES — Distinct Routes](https://cses.fi/problemset/task/1711) (Edge-disjoint paths)
- [1349. Maximum Students Taking Exam](https://leetcode.com/problems/maximum-students-taking-exam/) (Hard — Bipartite Matching / Min Cut)

### 2-SAT
- [CSES — Giant Pizza](https://cses.fi/problemset/task/1684) (Classic 2-SAT)
- [Codeforces 27D — Ring Road 2](https://codeforces.com/problemset/problem/27/D) (2200 — 2-SAT)
- [Codeforces 776D — The Door Problem](https://codeforces.com/problemset/problem/776/D) (2000 — 2-SAT / Parity DSU)
