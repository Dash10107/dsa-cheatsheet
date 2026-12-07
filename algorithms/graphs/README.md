# Graph Algorithms (Shortest Paths, MST, Topo Sort, SCC & Bridges)

Battle-tested graph templates covering the core shortest-path, connectivity, DAG, and decomposition algorithms across interviews, CSES, and Codeforces.

## When to Use (Recognition Signals)

| Problem Clue | Algorithm | Time Complexity |
| :--- | :--- | :--- |
| Non-negative edge weights, single source | **Dijkstra** (binary heap + stale-entry skip) | $O((V + E) \log V)$ |
| Edge weights in $\{0, 1\}$ (grids, switches, free/cost-1 moves) | **0-1 BFS** (`deque`) | $O(V + E)$ |
| Negative weights or **find a negative cycle** | **Bellman-Ford** + $N$-step parent backtrack | $O(V \cdot E)$ |
| All-pairs shortest path, $V \le 500$ | **Floyd-Warshall** | $O(V^3)$ |
| Dependency ordering / cycle detection on DAG | **Topological Sort (Kahn's BFS)** | $O(V + E)$ |
| Connect all vertices with minimum total edge cost | **Kruskal's MST** (Sort + DSU) | $O(E \log E)$ |
| Collapse directed cycles into a condensation DAG | **Tarjan's SCC** | $O(V + E)$ |
| Find critical edges / critical vertices (cut edges / vertices) | **Tarjan's Bridges & Articulation Points** | $O(V + E)$ |

## Common Pitfalls & Edge Cases

- **Dijkstra stale heap check (`if d > dist[u]: continue`):** Forgetting this causes $O(V \cdot E)$ TLE on dense or repeated-relaxation graphs!
- **Negative cycle reconstruction (CSES Cycle Finding):** Simply following `parent[x]` from the last relaxed node `x` may start on a tail *leaving* a negative cycle. Always step `x = parent[x]` exactly **$N$ times** first so `x` is guaranteed to lie inside the cycle, then walk until returning to `x`.
- **Parallel edges in Bridges:** Comparing `v == parent` fails when two parallel edges connect `u` and `v` (neither is a bridge!). Pass the incoming **edge index `pe`** instead of `parent` vertex so parallel edges are handled accurately.
- **Floyd-Warshall loop order:** Intermediate vertex `k` **must** be the outermost loop (`for k -> for i -> for j`).

## Templates

- **Python:** [`template.py`](./template.py) (0-indexed: Dijkstra, 0-1 BFS, Bellman-Ford + Negative Cycle, Floyd-Warshall, Kahn Topo, Kruskal MST, Tarjan SCC, Tarjan Bridges & Articulation Points)
- **C++20:** [`template.cpp`](./template.cpp) (full C++20 parity)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Shortest Paths & MST
- [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) (Medium — Dijkstra)
- [1368. Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) (Hard — 0-1 BFS)
- [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) (Medium — MST)
- [CSES — Shortest Routes I](https://cses.fi/problemset/task/1671) (Dijkstra)
- [CSES — Shortest Routes II](https://cses.fi/problemset/task/1672) (Floyd-Warshall)
- [CSES — Cycle Finding](https://cses.fi/problemset/task/1197) (Bellman-Ford negative cycle reconstruction)
- [Codeforces 20C — Dijkstra?](https://codeforces.com/problemset/problem/20/C) (1900)

### DAG, Topo Sort, SCC & Bridges
- [207. Course Schedule](https://leetcode.com/problems/course-schedule/) / [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (Medium — Kahn's Topo)
- [1192. Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) (Hard — Tarjan's Bridges)
- [1203. Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) (Hard — Hierarchical Topo Sort)
- [CSES — Course Schedule](https://cses.fi/problemset/task/1679) & [CSES — Planets and Kingdoms](https://cses.fi/problemset/task/1683) (SCC)
- [Codeforces 510C — Fox And Names](https://codeforces.com/problemset/problem/510/C) (1600 — Topo Sort)
