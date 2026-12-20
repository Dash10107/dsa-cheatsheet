# Algorithms & Patterns Templates (Python, C++20, Java)

> **Insert any template in 1 second:** Install [**DSA Templates** for VS Code](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) (`ext install dash10107.dsa-templates`), or install the zero-dependency CLI (`pip install dsa-templates` · `npx dsa-templates setup`). Browse the full searchable handbook at **[dash10107.github.io/dsa-cheatsheet](https://dash10107.github.io/dsa-cheatsheet/)**.

## Core Interview & Contest Patterns

| Pattern | Typical Time | Key Techniques | Templates |
| :--- | :--- | :--- | :--- |
| [Sliding Window](./sliding-window/) | $O(N)$ / $O(N \log K)$ | Fixed/variable window, Dual-Heap Median & L1 Cost, MEX | [Py](./sliding-window/template.py) · [Adv Py](./sliding-window/advanced_window.py) · [C++](./sliding-window/template.cpp) · [Adv C++](./sliding-window/advanced_window.cpp) · [Java](./sliding-window/Template.java) |
| [Two Pointers](./two-pointers/) | $O(N)$ | Sorted pairs, partitioning, deduplication | [Py](./two-pointers/template.py) · [C++](./two-pointers/template.cpp) · [Java](./two-pointers/Template.java) |
| [Binary Search](./binary-search/) | $O(\log N)$ | Sorted lookup, `first_true`/`last_true` on answer, Real BS, Ternary Search | [Py](./binary-search/template.py) · [Adv Py](./binary-search/advanced_bs.py) · [C++](./binary-search/template.cpp) · [Adv C++](./binary-search/advanced_bs.cpp) · [Java](./binary-search/Template.java) |
| [Prefix Sum](./prefix-sum/) | $O(1)$ query | 1D/2D range sums, subarray sum equals $K$ | [Py](./prefix-sum/template.py) · [C++](./prefix-sum/template.cpp) · [Java](./prefix-sum/Template.java) |
| [Monotonic Stack](./monotonic-stack/) | $O(N)$ | Next greater/smaller, histogram area, span | [Py](./monotonic-stack/template.py) · [C++](./monotonic-stack/template.cpp) · [Java](./monotonic-stack/Template.java) |
| [Monotonic Queue](./monotonic-queue/) | $O(N)$ | Sliding window min/max, DP optimization | [Py](./monotonic-queue/template.py) · [C++](./monotonic-queue/template.cpp) · [Java](./monotonic-queue/Template.java) |
| [DFS & BFS](./dfs-bfs/) | $O(V + E)$ | Graph/grid traversal, shortest unweighted path | [Py](./dfs-bfs/template.py) · [C++](./dfs-bfs/template.cpp) · [Java](./dfs-bfs/Template.java) |
| [Dynamic Programming](./dp/) | $O(N)$–$O(N \cdot 2^N)$ | 1D/2D, $O(N \log N)$ LIS, Knapsack, Bitmask, Digit, Interval | [Py](./dp/template.py) · [Adv Py](./dp/advanced_dp.py) · [C++](./dp/template.cpp) · [Adv C++](./dp/advanced_dp.cpp) · [Java](./dp/Template.java) |
| [Greedy](./greedy/) | $O(N \log N)$ | Intervals, scheduling, local-to-global choices | [Py](./greedy/template.py) · [C++](./greedy/template.cpp) · [Java](./greedy/Template.java) |
| [Backtracking](./backtracking/) | Exponential | Permutations, subsets, constraint search | [Py](./backtracking/template.py) · [C++](./backtracking/template.cpp) · [Java](./backtracking/Template.java) |
| [Divide & Conquer](./divide-and-conquer/) | $O(N \log N)$ | Merge sort, quick sort, max subarray | [Py](./divide-and-conquer/template.py) · [C++](./divide-and-conquer/template.cpp) · [Java](./divide-and-conquer/Template.java) |

## Advanced Competitive Programming Algorithms

| Domain | Typical Time | Key Techniques | Templates |
| :--- | :--- | :--- | :--- |
| [Graphs](./graphs/) | $O((V + E) \log V)$ | Dijkstra, 0-1 BFS, Bellman-Ford + Negative Cycle, Floyd, Kahn Topo, Kruskal MST, Iterative Tarjan SCC & Bridges | [Py](./graphs/template.py) · [C++](./graphs/template.cpp) |
| [Trees](./trees/) | $O(N \log N)$ | Transposed Binary Lifting LCA, Euler Tour, Double-BFS Diameter, Rerooting DP, Small-to-Large Merging | [Py](./trees/template.py) · [C++](./trees/template.cpp) |
| [String Algorithms](./string-algorithms/) | $O(N)$ | KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher's Palindromes | [Py](./string-algorithms/template.py) · [C++](./string-algorithms/template.cpp) |
| [Sqrt Decomposition & Mo's](./sqrt-decomposition/) | $O((N + Q)\sqrt{N})$ | Block Decomposition, Step-Size Bucketing, Serpentine Mo's Algorithm | [Py](./sqrt-decomposition/template.py) · [C++](./sqrt-decomposition/template.cpp) |
| [Network Flow & 2-SAT](./flow-and-2sat/) | $O(E\sqrt{V})$ / $O(N + M)$ | Iterative Dinic's Max Flow & Min Cut, Iterative-SCC 2-SAT | [Py](./flow-and-2sat/template.py) · [C++](./flow-and-2sat/template.cpp) |

---

Not sure which pattern fits a problem? Open the [Pattern Recognition Guide](../roadmaps/pattern-recognition.md) or the [Beginner Guide](../docs/start-here.md).
