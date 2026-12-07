# Roadmap

Where `dsa-cheatsheet` is heading, and where community contributions are most welcome.
Every item is tracked via GitHub issues and delivered through focused pull requests.
Items labelled `good first issue` (especially Java ports of new CP templates) are self-contained and beginner-friendly.

## Phase 0 — Open-Source Foundation & CI
- [x] Governance docs (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `MAINTAINERS.md`, `CHANGELOG.md`)
- [x] Issue forms, PR template, `CODEOWNERS`, label taxonomy, Dependabot
- [ ] Multi-language CI verification (Python `ruff` + `pytest`, C++20 `-Wall -Wextra`, Java `javac`, Markdown link checker)

## Phase 1 — Core Quality & Documentation Stability
- [ ] Fix all existing C++ and Java compilation errors across `algorithms/` and `data-structures/`
- [ ] Add missing `algorithms/sliding-window/Template.java` and optimize `DisjointSet::getSize()` to $O(1)$
- [ ] Fix broken `./patterns/*` links in root `README.md` and upgrade top-traffic guides (`arrays`, `sliding-window`, `linked-list`, `heap`)
- [ ] Add `pytest` unit & edge-case tests for all core data structures, algorithms, and utilities

## Phase 2 — Competitive Programming Battle Kit & Math Toolkit
- [ ] `cp-kit/`: Fast I/O starters (Python/PyPy, C++20 w/ PBDS & `splitmix64`), stress tester, constraint-to-complexity guide, Python-in-CP speed guide
- [ ] `utils/`: Linear Sieve + SPF factorization, precomputed `ModComb`, Matrix Exponentiation, Extended GCD + CRT, 2D Geometry / Convex Hull

## Phase 3 — Advanced Data Structures (Python + C++20, Java via `good first issue`)
- [ ] `data-structures/trie/` — Prefix Trie + Binary XOR Trie with deletion
- [ ] `data-structures/sparse-table/` — $O(1)$ Static RMQ / GCD / LCM
- [ ] `data-structures/fenwick-tree/` — Point BIT, XOR BIT, Dual-BIT `RangeFenwick`, 2D BIT, $k$-th order search
- [ ] `data-structures/segment-tree/` — Iterative SegTree, Generic Monoid SegTree, Lazy Propagation
- [ ] Upgrade `disjoint-set/` (Weighted/Parity DSU, Rollback DSU) and `sliding-window/` (Dual-Heap Median, Cost, Mex)

## Phase 4 — Advanced Algorithms & CP Classics
- [ ] `algorithms/graphs/` — Dijkstra, Bellman-Ford + negative cycle reconstruction, Floyd-Warshall, Topological Sort (Kahn), MST (Kruskal/Prim), SCC/Bridges/Articulation (Tarjan), 0-1 BFS
- [ ] `algorithms/trees/` — Euler Tour (`tin`/`tout`), Transposed Binary Lifting LCA, Rerooting DP, Small-to-Large Merging (DSU on Tree)
- [ ] `algorithms/string-algorithms/` — KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher
- [ ] `algorithms/sqrt-decomposition/` — Block Decomposition, Step-Size Bucketing, Mo's Algorithm
- [ ] Expand `algorithms/dp/` (Bitmask, Digit, Interval, $O(n \log n)$ LIS, Knapsack) and `algorithms/binary-search/` (BS on Answer, Float BS, Ternary Search)

## Phase 5 — Study Roadmaps & Searchable Docs Site
- [ ] `roadmaps/` — Pattern Recognition Matrix, Curated Interview Ladder (Easy → Hard), CP & CSES Progression Guide
- [ ] Optional MkDocs Material documentation site published via GitHub Pages

## Out of Scope
- Dumping hundreds of raw, uncurated problem solution files into this repository. Keep full problem archives in separate repositories and link curated ladders here.
