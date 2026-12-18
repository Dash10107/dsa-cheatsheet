# Heavy-Light Decomposition (HLD)

**Heavy-Light Decomposition (HLD)** partitions a rooted tree into vertex-disjoint **heavy paths** so that any root-to-node path crosses at most $\lfloor \log_2 N \rfloor$ light edges. Combined with an iterative Euler/HLD tour where each node's heavy child is visited first, every tree path $(u, v)$ decomposes into $O(\log N)$ contiguous base-array intervals $[l, r]$, and every subtree $u$ maps to a single contiguous interval $[l, r] = [\text{pos}[u], \text{pos}[u] + \text{size}[u] - 1]$.

Pairing HLD with a Fenwick Tree or Segment Tree supports dynamic path updates/queries in $O(\log^2 N)$ because each path spans $O(\log N)$ ranges. Subtree sum queries and point updates take $O(\log N)$ with a Fenwick Tree because each subtree is one contiguous range.

## When to Use (Recognition Signals)

- **Dynamic path queries + point/path updates** on a tree (e.g. path sum, path max/min, path GCD, path XOR) that cannot be handled by static LCA or Euler tour alone.
- **Combined path and subtree operations** on the same tree, since HLD's base array keeps both heavy chains and subtrees contiguous.
- **Edge-weighted tree queries** where edge weights can be updated online — push each edge's weight down to its deeper endpoint `pos[child]` and pass `is_edge=True` to `path_ranges`.

## Complexity Cheat Table

| Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Build (`HLD(n, adj, root)`) | $O(N)$ (100% iterative, zero recursion) | $O(N)$ |
| `lca(u, v)` | $O(\log N)$ | $O(1)$ |
| `path_ranges(u, v, is_edge=False)` | $O(\log N)$ intervals | $O(\log N)$ returned intervals |
| `subtree_range(u)` | $O(1)$ | $O(1)$ |
| Path query / update (with SegTree or BIT) | $O(\log^2 N)$ | $O(N)$ |

## Common Pitfalls & Edge Cases

- **Stack overflow on $N = 2 \cdot 10^5$ degenerate path trees:** Recursive DFS in Python hits `RecursionError` (default limit 1000) and in C++ can overflow the 8 MB stack on some judges. Both templates use a 100% iterative BFS + iterative DFS, so a $2 \cdot 10^5$-node line graph runs safely without increasing stack limits.
- **Vertex vs. edge queries (`is_edge`):** For vertex queries (`is_edge=False`), the final segment on the common heavy chain includes the LCA: `[pos[lca], pos[v]]`. For edge queries (`is_edge=True`), each edge `(parent[x], x)` is stored at `pos[x]`, so the LCA's own upward edge must be **excluded** by querying `[pos[lca] + 1, pos[v]]` (and returning `[]` when `u == v`). Similarly, for edge-weighted subtrees, query `[l + 1, r]` instead of `[l, r]`.
- **Non-commutative path order (directed $u \to v$):** `path_ranges(u, v)` returns intervals on the two climbing halves ($u \to \text{LCA}$ and $v \to \text{LCA}$) in **arbitrary chain order** with `l <= r` in the base array (top-down along each chain). If your monoid is **non-commutative** (e.g., matrix multiplication, hashes, or maximum subarray sum along a directed path $u \to v$), you must track `u`'s side and `v`'s side separately, reverse `u`'s side when merging upward, and maintain both forward and backward segment-tree aggregates.
- **Inclusive `[l, r]` convention:** Both `path_ranges(u, v)` and `subtree_range(u)` return **0-indexed inclusive** intervals `[l, r]` ($0 \le l \le r < N$). Convert to `[l, r + 1)` if your segment tree expects half-open intervals.

## Templates

- **Python:** [`template.py`](https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/heavy-light-decomposition/template.py) (`HLD`)
- **C++20:** [`template.cpp`](https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/heavy-light-decomposition/template.cpp) (`HLD`)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Core Practice
- [Library Checker — Vertex Add Path Sum](https://judge.yosupo.jp/problem/vertex_add_path_sum) (Classic point update + path sum with HLD + Fenwick Tree)
- [CSES — Path Queries](https://cses.fi/problemset/task/1138) (Point update + root-to-node / path sum)
- [CSES — Path Queries II](https://cses.fi/problemset/task/2134) (Point update + path maximum — classic HLD + Iterative Segment Tree)
- [SPOJ — QTREE (Query on a Tree)](https://www.spoj.com/problems/QTREE/) (Edge-weighted `is_edge=True` path max + edge update)

### Hard & Competitive Programming
- [Library Checker — Vertex Set Path Composite](https://judge.yosupo.jp/problem/vertex_set_path_composite) (Non-commutative affine functions along $u \to v$)
- [Codeforces 343D — Water Tree](https://codeforces.com/problemset/problem/343/D) (Subtree assign 1 + ancestor path assign 0)
- [Codeforces 1009F — Dominant Indices](https://codeforces.com/problemset/problem/1009/F) (Heavy-light / DSU-on-tree style chain merging)
