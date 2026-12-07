# Pattern Recognition Decision Matrix

Use this table during contests and interviews to jump straight from **problem signals & constraints** to the right data structure or algorithm.

---

## 1. Subarrays, Substrings & Sequences

| Signal in the Problem | Pattern / Template | Where in Repo |
| :--- | :--- | :--- |
| Contiguous subarray/substring with monotonic expand/shrink condition (all positives, distinct count $\le k$, frequency match) | **Sliding Window** | [`algorithms/sliding-window/`](../algorithms/sliding-window/) |
| Sorted array pairs/triplets, partitioning, palindrome inward scan | **Two Pointers** | [`algorithms/two-pointers/`](../algorithms/two-pointers/) |
| Subarray sum equals $K$ (with **negative** numbers!) or static 1D/2D range sums | **Prefix Sum + HashMap** | [`algorithms/prefix-sum/`](../algorithms/prefix-sum/) |
| Next greater/smaller element, histogram area, subarray min/max contribution | **Monotonic Stack** | [`algorithms/monotonic-stack/`](../algorithms/monotonic-stack/) |
| Sliding window min/max or $O(1)$ DP transition over a fixed window | **Monotonic Queue (Deque)** | [`algorithms/monotonic-queue/`](../algorithms/monotonic-queue/) |
| *"Minimize the maximum"* or *"Maximize the minimum"* with monotonic feasibility check | **Binary Search on Answer** | [`algorithms/binary-search/`](../algorithms/binary-search/) |

---

## 2. Range Queries & Dynamic Arrays

| Signal in the Problem | Pattern / Template | Where in Repo |
| :--- | :--- | :--- |
| Static array + $O(1)$ `min` / `max` / `gcd` / `&` / `\|` queries | **Sparse Table** | `data-structures/sparse-table/` |
| Point add + Range sum / Inversion counting / $k$-th smallest order statistic | **Fenwick Tree (BIT)** | `data-structures/fenwick-tree/` |
| Range add + Range sum (no assign/min/max needed) | **Dual-BIT (`RangeFenwick`)** | `data-structures/fenwick-tree/` |
| Point update + non-invertible or non-commutative monoid (`min`, `max`, max subarray sum, matrix) | **Iterative Monoid Segment Tree** | `data-structures/segment-tree/` |
| Range add + Range assign + Range sum/min/max | **Lazy Segment Tree** | `data-structures/segment-tree/` |
| Updates with arbitrary stride $k$ (`for i in range(l, r + 1, k)`) | **Step-Size Bucketing** ($k < \sqrt{N}$ diff array vs $k \ge \sqrt{N}$ loop) | `algorithms/sqrt-decomposition/` |
| Offline static range queries where adding/removing 1 element is $O(1)$ (distinct count, frequency squares) | **Mo's Algorithm** (serpentine sort) | `algorithms/sqrt-decomposition/` |

---

## 3. Graphs & Trees

| Signal in the Problem | Pattern / Template | Where in Repo |
| :--- | :--- | :--- |
| Unweighted shortest path, grid flood-fill, multi-source spread | **BFS / DFS** | [`algorithms/dfs-bfs/`](../algorithms/dfs-bfs/) |
| Dynamic connectivity, cycle detection in undirected graph, grouping | **Disjoint Set (DSU)** | [`data-structures/disjoint-set/`](../data-structures/disjoint-set/) |
| Non-negative weighted shortest path | **Dijkstra** | `algorithms/graphs/` |
| Edge weights $\in \{0, 1\}$ | **0-1 BFS (`deque`)** | `algorithms/graphs/` |
| Negative weights or reconstruct a negative cycle | **Bellman-Ford** ($N$-step backtrack) | `algorithms/graphs/` |
| All-pairs shortest path with $V \le 500$ | **Floyd-Warshall** | `algorithms/graphs/` |
| Course prerequisites, DAG ordering, longest path in DAG | **Kahn's Topological Sort** | `algorithms/graphs/` |
| Minimum cost to connect all nodes | **Kruskal's MST** | `algorithms/graphs/` |
| Compress directed cycles into a DAG / critical edges or vertices | **Tarjan SCC / Bridges / Articulation** | `algorithms/graphs/` |
| $k$-th ancestor, LCA, distance between tree nodes | **Transposed Binary Lifting LCA** | `algorithms/trees/` |
| Subtree updates/queries or tree path XOR queries | **Euler Tour + BIT / SegTree** | `algorithms/trees/` |
| Answer needed for every possible root (sum of distances, max depth) | **Two-Pass Rerooting DP** | `algorithms/trees/` |
| Distinct colors / frequency aggregates per subtree (offline, no updates) | **Small-to-Large Merging (DSU on Tree)** | `algorithms/trees/` |

---

## 4. Strings, Bits & Math

| Signal in the Problem | Pattern / Template | Where in Repo |
| :--- | :--- | :--- |
| Prefix lookup, word dictionary, max/min XOR over dynamic set | **Prefix Trie / Binary XOR Trie** | `data-structures/trie/` |
| Exact pattern search, string borders, shortest repeating period | **KMP / Z-Algorithm** | `algorithms/string-algorithms/` |
| $O(1)$ substring equality, longest duplicate substring | **Anti-Hack Double Rolling Hash** | `algorithms/string-algorithms/` |
| Longest palindrome or count all palindromic substrings ($N \le 10^6$) | **Manacher's Algorithm** | `algorithms/string-algorithms/` |
| $N \le 20$ subset selection, TSP, bin-packing / rides | **Bitmask DP** ($O(N \cdot 2^N)$ or $O(3^N)$) | [`algorithms/dp/`](../algorithms/dp/) |
| Count numbers in $[L, R]$ ($R \le 10^{18}$) matching digit rules | **Digit DP** `(pos, tight, started, state)` | [`algorithms/dp/`](../algorithms/dp/) |
| Linear recurrence or $K$-step graph walk count with $K \le 10^{18}$ | **Matrix Exponentiation** | [`utils/`](../utils/) |
| Many queries of prime factorization for $X \le 10^7$ | **Linear Sieve + SPF** | [`utils/`](../utils/) |
| Many modular $\binom{n}{r} \bmod P$ queries | **Precomputed `ModComb` (`fact`/`inv_fact`)** | [`utils/`](../utils/) |
