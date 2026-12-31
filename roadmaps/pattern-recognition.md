# Pattern Recognition Decision Matrix

Use this table during contests and interviews to jump straight from **problem signals & constraints** to the right data structure or algorithm.

---

## Quick Reference: Top 25 Interview Patterns

Match the wording of the problem, open the template, or type the snippet prefix in your editor ([how to install the snippets](../docs/snippets-reference.md)). The sections below go deeper and cover the less common patterns.

| # | Problem Signal / Clue | Pattern | Template | Snippet Prefix | Time Complexity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | *"Two numbers in a **sorted** array that add up to a target"*, triplets with sum zero | **Two Pointers** | [`algorithms/two-pointers/template.py`](../algorithms/two-pointers/template.py) | `dsa-tp` | $O(N)$ for a pair, $O(N^2)$ for triplets |
| 2 | *"Longest substring without repeating characters"*, *"smallest window containing…"* | **Sliding Window** | [`algorithms/sliding-window/template.py`](../algorithms/sliding-window/template.py) | `dsa-sw` | $O(N)$ |
| 3 | *"Subarray sum equals K"*, values may be negative | **Prefix Sum + HashMap** | [`algorithms/prefix-sum/template.py`](../algorithms/prefix-sum/template.py) | `dsa-pref` | $O(N)$ |
| 4 | *"Next greater element"*, *"largest rectangle in a histogram"* | **Monotonic Stack** | [`algorithms/monotonic-stack/template.py`](../algorithms/monotonic-stack/template.py) | `dsa-mstack` | $O(N)$ |
| 5 | *"Maximum of every window of size K"* | **Monotonic Queue** | [`algorithms/monotonic-queue/template.py`](../algorithms/monotonic-queue/template.py) | `dsa-mqueue` | $O(N)$ |
| 6 | Sorted or rotated array, *"first / last position of a value"* | **Binary Search** | [`algorithms/binary-search/template.py`](../algorithms/binary-search/template.py) | `dsa-bs` | $O(\log N)$ |
| 7 | *"Minimize the maximum"*, *"smallest capacity that still works"* | **Binary Search on Answer** | [`algorithms/binary-search/advanced_bs.py`](../algorithms/binary-search/advanced_bs.py) | `dsa-bs-ans` | $O(\log R)$ checks for an answer range of size $R$ |
| 8 | *"Kth largest element"*, *"top K frequent"*, *"median of a stream"* | **Heap** | [`data-structures/heap/template.py`](../data-structures/heap/template.py) | `dsa-heap` | $O(N \log K)$ for top K, $O(\log N)$ per stream insert |
| 9 | *"Shortest path in an unweighted grid"*, *"number of islands"*, level order | **BFS / DFS** | [`algorithms/dfs-bfs/template.py`](../algorithms/dfs-bfs/template.py) | `dsa-dfsbfs` | $O(V + E)$, $O(R \cdot C)$ on a grid |
| 10 | *"Cheapest / fastest route"* with non-negative weights | **Dijkstra** | [`algorithms/graphs/template.py`](../algorithms/graphs/template.py) | `dsa-graph` | $O((V + E) \log V)$ |
| 11 | *"Course schedule"*, tasks with prerequisites | **Topological Sort (Kahn)** | [`algorithms/graphs/template.py`](../algorithms/graphs/template.py) | `dsa-graph` | $O(V + E)$ |
| 12 | *"Minimum cost to connect all points"*, minimum spanning tree | **Kruskal's MST** | [`algorithms/graphs/template.py`](../algorithms/graphs/template.py) | `dsa-graph` | $O(E \log E)$ |
| 13 | *"Are these two connected?"* while edges are added, *"redundant connection"* | **Disjoint Set (DSU)** | [`data-structures/disjoint-set/template.py`](../data-structures/disjoint-set/template.py) | `dsa-dsu` | $O(\alpha(N))$ amortized per operation |
| 14 | *"All permutations / combinations / subsets"*, N-Queens, Sudoku | **Backtracking** | [`algorithms/backtracking/template.py`](../algorithms/backtracking/template.py) | `dsa-bt` | Exponential: $O(N \cdot N!)$ for permutations |
| 15 | *"Fewest coins"*, *"edit distance"*, *"longest common subsequence"* | **Dynamic Programming** | [`algorithms/dp/template.py`](../algorithms/dp/template.py) | `dsa-dp` | States × transitions: $O(N \cdot M)$ for two strings |
| 16 | *"Longest increasing subsequence"* with large $N$ | **LIS with Binary Search** | [`algorithms/dp/advanced_dp.py`](../algorithms/dp/advanced_dp.py) | `dsa-dp-adv` | $O(N \log N)$ |
| 17 | *"Visit every city once"*, choose a subset with $N \le 20$ | **Bitmask DP** | [`algorithms/dp/advanced_dp.py`](../algorithms/dp/advanced_dp.py) | `dsa-dp-adv` | $O(N^2 \cdot 2^N)$ for TSP |
| 18 | *"Words starting with a prefix"*, *"maximum XOR with a set"* | **Trie / Binary XOR Trie** | [`data-structures/trie/template.py`](../data-structures/trie/template.py) | `dsa-trie` | $O(L)$ per word of length $L$ |
| 19 | *"Find every occurrence of a pattern in a text"* | **KMP / Z-Algorithm** | [`algorithms/string-algorithms/template.py`](../algorithms/string-algorithms/template.py) | `dsa-kmp` | $O(N + M)$ |
| 20 | *"Longest palindromic substring"*, count palindromic substrings | **Manacher's Algorithm** | [`algorithms/string-algorithms/template.py`](../algorithms/string-algorithms/template.py) | `dsa-kmp` | $O(N)$ |
| 21 | *"Range sum with point updates"*, *"count inversions"* | **Fenwick Tree (BIT)** | [`data-structures/fenwick-tree/template.py`](../data-structures/fenwick-tree/template.py) | `dsa-bit` | $O(\log N)$ per operation |
| 22 | *"Range min / max / sum with range updates"* | **Lazy Segment Tree** | [`data-structures/segment-tree/template.py`](../data-structures/segment-tree/template.py) | `dsa-seg` | $O(\log N)$ per operation |
| 23 | *"Range minimum query"* on an array that never changes | **Sparse Table** | [`data-structures/sparse-table/template.py`](../data-structures/sparse-table/template.py) | `dsa-sparse` | $O(N \log N)$ build, $O(1)$ per query |
| 24 | *"Lowest common ancestor"*, *"distance between two tree nodes"* | **Binary Lifting LCA** | [`algorithms/trees/template.py`](../algorithms/trees/template.py) | `dsa-lca` | $O(N \log N)$ build, $O(\log N)$ per query |
| 25 | *"Nth term of a linear recurrence"* with $N$ up to $10^{18}$ | **Matrix Exponentiation** | [`utils/matrix_expo.py`](../utils/matrix_expo.py) | `dsa-matpow` | $O(K^3 \log N)$ for a $K \times K$ matrix |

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
