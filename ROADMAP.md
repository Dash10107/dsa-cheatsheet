# Roadmap

Where `dsa-cheatsheet` is heading, and where community contributions are most welcome.
Items labelled [`good first issue`](https://github.com/Dash10107/dsa-cheatsheet/labels/good%20first%20issue) (especially Java ports of new CP templates) are self-contained and beginner-friendly.

## Phase 0 — Open-Source Foundation & CI
- [x] Governance docs (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `MAINTAINERS.md`, `CHANGELOG.md`, `CITATION.cff`, `THIRD_PARTY_NOTICES.md`)
- [x] Issue forms, PR template, `CODEOWNERS`, label taxonomy, Dependabot, pre-commit, branch protection
- [x] Multi-language CI (Python `pytest`, C++20 GCC, Java 21, Markdown link checker), CodeQL, OpenSSF Scorecard, PR title lint

## Phase 1 — Core Quality & Documentation Stability
- [x] Fixed all existing C++20 and Java compilation errors across `algorithms/` and `data-structures/`
- [x] Added missing `algorithms/sliding-window/Template.java` and optimized `DisjointSet::getSize()` to $O(\alpha(n))$
- [x] Fixed broken `./patterns/*` links, overhauled root `README.md`, and upgraded top-traffic guides (`arrays`, `sliding-window`, `linked-list`, `heap`)
- [x] Added `pytest` unit & randomized differential test suite across core and advanced templates

## Phase 2 — Competitive Programming Battle Kit & Math Toolkit
- [x] `cp-kit/`: Fast I/O starters (Python/PyPy, C++20 w/ PBDS & `splitmix64`), stress tester, Python-in-CP speed guide, bitmask tricks
- [x] `utils/`: Linear Sieve + SPF factorization, precomputed `ModComb`, Matrix Exponentiation, non-coprime CRT, 2D Geometry / Convex Hull

## Phase 3 — Advanced Data Structures (Python + C++20; Java via `good first issue`)
- [x] `data-structures/trie/` — Prefix Trie + Binary XOR Trie with deletion
- [x] `data-structures/sparse-table/` — $O(1)$ Static RMQ / GCD / bitwise AND-OR
- [x] `data-structures/fenwick-tree/` — Point BIT + `lower_bound`, Dual-BIT `RangeFenwick`, `XorFenwick`
- [x] `data-structures/segment-tree/` — Bottom-up Monoid SegTree, Lazy Propagation (`range_add` + `range_assign`)
- [x] `disjoint-set/` (`WeightedDSU`, `RollbackDSU`) and `sliding-window/` (Dual-Heap Median, Cost, Mex)

## Phase 4 — Advanced Algorithms & CP Classics
- [x] `algorithms/graphs/` — Dijkstra, 0-1 BFS, Bellman-Ford + Negative Cycle, Floyd-Warshall, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges
- [x] `algorithms/trees/` — Transposed Binary Lifting LCA, Euler Tour, Double-BFS Diameter, Rerooting DP, Small-to-Large Merging
- [x] `algorithms/string-algorithms/` — KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher
- [x] `algorithms/sqrt-decomposition/` — Block Decomposition, Step-Size Bucketing, Serpentine Mo's Algorithm
- [x] `algorithms/dp/` (Bitmask, Digit, Interval, $O(N \log N)$ LIS, Knapsack) and `algorithms/binary-search/` (BS on Answer, Float BS, Ternary Search)
- [x] `algorithms/flow-and-2sat/` — Dinic's Max Flow / Min Cut + Iterative-SCC 2-SAT

## Phase 5 — Roadmaps, Docs Site & Next Horizons
- [x] `roadmaps/` — Pattern Recognition Matrix, Curated Interview Ladder, CP & CSES Progression Guide
- [x] Auto-generated MkDocs Material handbook site published to GitHub Pages
- [ ] Community Java ports for all new CP modules (tracked via `good first issue`)
- [ ] Heavy-Light Decomposition (HLD), Centroid Decomposition, Persistent Segment Tree, Aho-Corasick, and Suffix Automaton (SAM)
- [ ] Min-Cost Max-Flow (MCMF) and Convex Hull Trick (Li Chao Tree)

## Out of Scope
- Dumping hundreds of raw, uncurated problem solution files into this repository. Keep full problem archives in separate repositories and link curated ladders here.
