# Tree Algorithms (LCA, Euler Tour, Rerooting DP & Small-to-Large)

Battle-tested iterative tree templates engineered to survive $N = 2 \cdot 10^5$ skewed line-tree test cases without stack overflow in both Python/PyPy and C++20.

## When to Use (Recognition Signals)

| Problem Clue | Technique | Time Complexity |
| :--- | :--- | :--- |
| $k$-th ancestor, Lowest Common Ancestor, or path distance queries ($Q \le 2 \cdot 10^5$) | **Transposed Binary Lifting LCA** (`up[j][node]`) | $O(N \log N)$ build, $O(\log N)$ query |
| Point update + **subtree sum / XOR / min** (or path-to-root update) | **Euler Tour Flattening** (`[tin[u], tout[u]]`) + BIT/SegTree | $O(N)$ flatten + $O(\log N)$ per query |
| Tree diameter or max distance from every node | **Double-BFS Diameter** (endpoints $A, B$; max dist = $\max(d_A[u], d_B[u])$) | $O(N)$ |
| Answer depends on choosing *each* node as the root (e.g., sum of distances) | **Two-Pass Rerooting DP** (bottom-up + top-down) | $O(N)$ |
| Distinct colors / frequency map per subtree (no updates) | **Small-to-Large Merging (DSU on Tree)** | $O(N \log N)$ total set merges |

## Common Pitfalls & Edge Cases

- **Stack overflow on deep trees:** Codeforces and CSES routinely include a path graph of length $N = 2 \cdot 10^5$. Every Python template here is **100% iterative** (flat-list BFS + reversed post-order pass).
- **Transposed Binary Lifting layout:** Store `up[j][node]` instead of `up[node][j]` and alias `prev = up[j - 1]`, `curr = up[j]` during precomputation. Use `k.bit_length() - 1` jumps instead of scanning all 20 bits.
- **Root's parent in Binary Lifting:** Setting `up[0][root] = root` lets `lca(u, v)` run without bounds checks, while `kth_ancestor(u, k)` should check `if k > depth[u]: return -1` up front.
- **Small-to-Large swap:** Always swap references when `len(child_set) > len(node_set)` before calling `.update()` so each element moves at most $O(\log N)$ times.

## Templates

- **Python:** [`template.py`](./template.py) (`BinaryLiftingLCA`, `euler_tour`, `tree_diameter`, `sum_of_distances_rerooting`, `distinct_colors_small_to_large`)
- **C++20:** [`template.cpp`](./template.cpp) (full C++20 parity)
- **Java:** [`Template.java`](./Template.java) (`BinaryLiftingLCA`, `EulerTour`, rerooting, small to large)

## Curated Problem Ladder

### CSES Trees Track
- [CSES — Tree Diameter](https://cses.fi/problemset/task/1131)
- [CSES — Tree Distances I](https://cses.fi/problemset/task/1132) (Double-BFS endpoints)
- [CSES — Tree Distances II](https://cses.fi/problemset/task/1133) (Rerooting DP)
- [CSES — Company Queries I](https://cses.fi/problemset/task/1687) ($k$-th ancestor)
- [CSES — Company Queries II](https://cses.fi/problemset/task/1688) (Binary Lifting LCA)
- [CSES — Distance Queries](https://cses.fi/problemset/task/1135)
- [CSES — Subtree Queries](https://cses.fi/problemset/task/1137) (Euler Tour + BIT)
- [CSES — Distinct Colors](https://cses.fi/problemset/task/1139) (Small-to-Large Merging)

### LeetCode Hard & Codeforces
- [834. Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) (Hard — Rerooting DP)
- [1483. Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node/) (Hard — Binary Lifting)
- [3841. Palindromic Path Queries in a Tree](https://leetcode.com/problems/palindromic-path-queries-in-a-tree/) (Hard — Euler Tour + XOR BIT + LCA)
- [Codeforces 600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) (2300 — Small-to-Large Merging)
