# VS Code Snippets & Template Reference

> Auto-generated from `registry.json` and `snippets/` by `scripts/build_registry.py`.
> Install all snippets in one command with `dsa setup` (or `dsa setup --prefix-only` for `dsa-*` triggers only).

## Quick Ergonomic Contest Snippets

Hand-crafted snippets with interactive cursor tab-stops (`$1`, `$0`) for fast contest typing:

| Language | Snippet | Triggers (`Tab`) | Description |
| :--- | :--- | :--- | :--- |
| Python | CP Quick Starter (Codeforces Python) | `dsa-cp-quick`, `cpq` | Minimal Codeforces Python multi-test fast I/O starter (cursor lands in solve) |
| Python | Modular Factorial + InvFact (Python) | `dsa-fact`, `fact` | Precompute modular factorials, inverse factorials, and O(1) nCr |
| C++20 | CP Quick Starter (C++20) | `dsa-cp-quick`, `cpq` | Minimal C++20 Codeforces starter with fast I/O (cursor lands in solve) |
| C++20 | Modular Factorial + InvFact (C++20) | `dsa-fact`, `fact` | Precompute modular factorials, inverse factorials, and O(1) nCr in C++20 |

## Full Template Catalog (CLI + Snippets)

Use any **Template ID** with `dsa get <id> --lang <py|cpp|java> --copy`, or type its **VS Code Trigger** + `Tab`:

| Template ID | VS Code Triggers | Languages | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `cp-starter` | `dsa-cp` / `cp` | `cpp, py` | `starter` | Contest fast I/O starter (Python anti-hack + @bootstrap / C++20 splitmix64 + PBDS) |
| `sorted-list` | `dsa-sl` / `sl` | `cpp, java, py` | `data-structure` | Pure-Python sqrt-bucketed SortedList (for Codeforces), C++20 OrderedMultiset & Java TreeMap multiset |
| `coord-compress` | `dsa-compress` / `compress` | `cpp, py` | `math` | Map arbitrary values (+/-10^18) into dense 0..U-1 ranks for BIT/SegTree |
| `dsu` | `dsa-dsu` / `dsu` | `cpp, java, py` | `data-structure` | Union-Find with path compression & O(1) component size |
| `dsu-advanced` | `dsa-dsu-adv` / `wdsu` | `cpp, py` | `data-structure` | Weighted (Potential) DSU for difference/parity checks + undoable RollbackDSU |
| `trie` | `dsa-trie` / `trie` | `cpp, java, py` | `data-structure` | Multiplicity Prefix Trie + Binary XOR Trie with lazy deletion |
| `sparse-table` | `dsa-sparse` / `sparse` | `cpp, py` | `data-structure` | O(1) static range min/max/gcd/AND/OR with transposed cache-friendly layout |
| `fenwick` | `dsa-bit` / `bit` | `cpp, py` | `data-structure` | 0-indexed FenwickTree (O(n) build + lower_bound), Dual-BIT RangeFenwick & XorFenwick |
| `segtree` | `dsa-seg` / `seg` | `cpp, py` | `data-structure` | Bottom-up non-commutative IterativeSegmentTree + range_add/range_assign LazySegmentTree |
| `li-chao-tree` | `dsa-lichao` / `lichao` | `cpp, py` | `data-structure` | Dynamic sparse Li Chao Tree for online min/max linear function queries in O(log X) |
| `hld` | `dsa-hld` / `hld` | `cpp, py` | `data-structure` | 100% iterative Heavy-Light Decomposition with LCA, path_ranges, and subtree_range |
| `graphs` | `dsa-graph` / `dijkstra` | `cpp, java, py` | `algorithm` | Dijkstra, 0-1 BFS, Bellman-Ford negative cycle, Floyd-Warshall, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges |
| `trees` | `dsa-lca` / `lca` | `cpp, py` | `algorithm` | 100% iterative Transposed Binary Lifting LCA, Euler Tour, Diameter, Rerooting DP, Small-to-Large |
| `strings` | `dsa-kmp` / `kmp` | `cpp, py` | `algorithm` | KMP prefix function, Z-Algorithm, Anti-Hack Double Rolling Hash, and Manacher's O(N) palindromes |
| `sqrt` | `dsa-mo` / `mo` | `cpp, py` | `algorithm` | SqrtBlockArray, Step-Size Bucketing (LC 3655), and Serpentine Mo's Algorithm |
| `flow-2sat` | `dsa-dinic` / `dinic` | `cpp, py` | `algorithm` | Dinic's Max Flow & Min Cut (current-arc opt) + Iterative-SCC 2-SAT solver |
| `dp-advanced` | `dsa-dp-adv` / `dpadv` | `cpp, py` | `algorithm` | O(N log N) LIS reconstruction, 0/1/Unbounded/Bounded Knapsack, Bitmask, Digit & Interval DP |
| `bs-advanced` | `dsa-bs-ans` / `bsans` | `cpp, py` | `algorithm` | first_true/last_true BS on answer, fixed-iteration Real BS, and Ternary Search |
| `window-median` | `dsa-win-med` / `winmed` | `cpp, py` | `algorithm` | O(N log K) Dual-Heap Sliding Window Median & L1 Cost + Sliding Window MEX |
| `number-theory` | `dsa-math` / `nt` | `cpp, py` | `math` | Linear Sieve + SPF factorization, O(1) ModComb (nCr/Catalan), and non-coprime CRT |
| `matrix-expo` | `dsa-matpow` / `matpow` | `py` | `math` | O(K^3 log N) modular matrix multiplication, matrix power & linear recurrence |
| `geometry` | `dsa-geo` / `geo` | `py` | `math` | Exact-integer 2D cross/dot/orient, segment intersection, Shoelace area & Convex Hull |
| `sliding-window` | `dsa-sw` / `sw` | `cpp, java, py` | `algorithm` | Fixed-size & variable-size sliding window templates |
| `two-pointers` | `dsa-tp` / `tp` | `cpp, java, py` | `algorithm` | Opposite-ends & same-direction two pointers templates |
| `binary-search` | `dsa-bs` / `bs` | `cpp, java, py` | `algorithm` | Standard binary search, first/last occurrence, and rotated array search |
| `prefix-sum` | `dsa-pref` / `pref` | `cpp, java, py` | `algorithm` | 1D/2D prefix sums and subarray-sum-equals-K templates |
| `monotonic-stack` | `dsa-mstack` / `mstack` | `cpp, java, py` | `algorithm` | Next greater/smaller element & histogram area templates |
| `monotonic-queue` | `dsa-mqueue` / `mqueue` | `cpp, java, py` | `algorithm` | Monotonic deque for O(N) sliding window min/max |
| `dfs-bfs` | `dsa-dfsbfs` / `dfsbfs` | `cpp, java, py` | `algorithm` | Graph and grid DFS/BFS traversal templates |
| `dp` | `dsa-dp` / `dp` | `cpp, java, py` | `algorithm` | Core 1D/2D dynamic programming templates |
| `backtracking` | `dsa-bt` / `bt` | `cpp, java, py` | `algorithm` | Permutations, combinations, subsets, and constraint-search templates |
| `heap` | `dsa-heap` / `heap` | `cpp, java, py` | `data-structure` | Min/max heap and top-K priority queue templates |
