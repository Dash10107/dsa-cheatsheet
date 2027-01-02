"""Meta descriptions for the docs site, keyed by the page's path inside the generated docs tree.

Search engines usually show this text under the page title in results, so each entry should say
plainly what the page contains, in under ~160 characters. Mention Java only where the topic has a
Java template. `tests/test_page_descriptions.py` fails if a topic folder has no entry here.
"""

from __future__ import annotations

PAGE_DESCRIPTIONS: dict[str, str] = {
    # Site pages
    "index.md": "Data structure and algorithm templates in Python, C++ and Java for competitive programming and coding interviews, with complexity notes and practice problems.",
    "start-here.md": "A beginner's guide to DSA and competitive programming: which language to pick, a four-week study plan, and the mistakes that most often cause WA and TLE.",
    "cli.md": "How to use the dsa-templates CLI: install VS Code snippets, create contest folders, run solutions against sample input, and copy templates to the clipboard.",
    "snippets-reference.md": "Every VS Code snippet trigger in dsa-templates, with the template it inserts and the languages it supports (Python, C++ and Java).",
    "utils.md": "Competitive programming utilities in Python and C++: coordinate compression, sieve, modular combinatorics, CRT, matrix exponentiation and 2D geometry.",
    "cp-kit/cheatsheets/modular-arithmetic.md": "Modular arithmetic and integer overflow in Python, C++ and Java: safe add/subtract/multiply, modular inverses, and 64-bit widening traps.",
    # Data structures
    "data-structures/arrays.md": "Array techniques in Python, C++ and Java: Kadane's algorithm, difference arrays and in-place transforms, with common mistakes and LeetCode problems.",
    "data-structures/binary-tree.md": "Binary tree templates in Python, C++ and Java: DFS and BFS traversals, depth and path sums, with practice problems.",
    "data-structures/bst.md": "Binary search tree templates in Python, C++ and Java: search, insert, delete and validation, with practice problems.",
    "data-structures/disjoint-set.md": "Disjoint set union (union-find) in Python, C++ and Java, with path compression, component sizes, weighted DSU and rollback DSU.",
    "data-structures/fenwick-tree.md": "Fenwick tree (binary indexed tree) in Python, C++ and Java: point update, range sum, range update and lower_bound on prefix sums.",
    "data-structures/hashmap.md": "Hash map patterns in Python, C++ and Java: counting, fast lookups, grouping and prefix-sum maps, with practice problems.",
    "data-structures/heap.md": "Heap and priority queue templates in Python, C++ and Java: top-K, running median, k-way merge and scheduling problems.",
    "data-structures/heavy-light-decomposition.md": "100% iterative Heavy-Light Decomposition (HLD) in Python and C++ for O(log^2 N) tree path and subtree queries, LCA, and edge-weighted trees.",
    "data-structures/li-chao-tree.md": "Li Chao tree in Python and C++ for online minimum and maximum evaluation of linear functions y = mx + b without monotonic slope or query assumptions.",
    "data-structures/linked-list.md": "Linked list templates in Python, C++ and Java: dummy head, reversal, Floyd's cycle detection and LRU cache, with practice problems.",
    "data-structures/queue.md": "Queue and deque templates in Python, C++ and Java: level-order traversal, sliding window maximum and queue design problems.",
    "data-structures/segment-tree.md": "Segment tree in Python, C++ and Java: an iterative segment tree for any monoid and a lazy propagation tree for range add and range assign.",
    "data-structures/sorted-list.md": "A pure-Python SortedList for Codeforces (no sortedcontainers needed) and a C++ ordered multiset using PBDS, with order statistics.",
    "data-structures/sparse-table.md": "Sparse table in Python, C++ and Java for O(1) static range minimum, maximum, GCD, AND and OR queries after O(N log N) preprocessing.",
    "data-structures/stack.md": "Stack templates in Python, C++ and Java: bracket matching, expression evaluation, min stack and next greater element.",
    "data-structures/strings.md": "String techniques in Python, C++ and Java: frequency counts, palindromes, anagrams and character windows, with practice problems.",
    "data-structures/trie.md": "Trie in Python, C++ and Java: prefix counting with deletion, and a binary XOR trie for maximum and minimum XOR queries.",
    # Algorithms
    "algorithms/backtracking.md": "Backtracking templates in Python, C++ and Java: permutations, combinations, subsets, N-Queens and Sudoku, with practice problems.",
    "algorithms/binary-search.md": "Binary search in Python, C++ and Java: lower and upper bound, binary search on the answer, real-valued search and ternary search.",
    "algorithms/dfs-bfs.md": "DFS and BFS templates in Python, C++ and Java for graphs and grids: connected components, flood fill and shortest paths in unweighted graphs.",
    "algorithms/divide-and-conquer.md": "Divide and conquer in Python, C++ and Java: merge sort, quicksort, counting inversions and maximum subarray.",
    "algorithms/dp.md": "Dynamic programming templates in Python, C++ and Java: 1D and 2D DP, LIS in O(N log N), knapsack variants, bitmask, digit and interval DP.",
    "algorithms/flow-and-2sat.md": "Dinic's maximum flow and minimum cut in Python and C++, plus a 2-SAT solver using strongly connected components.",
    "algorithms/graphs.md": "Graph algorithms in Python, C++ and Java: Dijkstra, 0-1 BFS, Bellman-Ford, Floyd-Warshall, topological sort, Kruskal's MST, SCC and bridges.",
    "algorithms/greedy.md": "Greedy algorithm templates in Python, C++ and Java: interval scheduling, jump game, gas station and exchange-argument problems.",
    "algorithms/monotonic-queue.md": "Monotonic queue (deque) in Python, C++ and Java for sliding window minimum and maximum in O(N) and for optimising DP transitions.",
    "algorithms/monotonic-stack.md": "Monotonic stack in Python, C++ and Java: next greater and smaller element, largest rectangle in a histogram and stock span.",
    "algorithms/prefix-sum.md": "Prefix sums in Python, C++ and Java: 1D and 2D range sums, subarray sum equals K, pivot index and product of array except self.",
    "algorithms/sliding-window.md": "Sliding window templates in Python, C++ and Java: fixed and variable windows, longest substring problems and sliding window median.",
    "algorithms/sqrt-decomposition.md": "Sqrt decomposition and Mo's algorithm in Python and C++ for offline range queries, with block decomposition and step-size bucketing.",
    "algorithms/string-algorithms.md": "String algorithms in Python, C++ and Java: KMP, Z-function, double rolling hash, Manacher's algorithm and Aho-Corasick.",
    "algorithms/trees.md": "Tree algorithms in Python, C++ and Java: LCA with binary lifting, Euler tour, tree diameter, rerooting DP and small-to-large merging.",
    "algorithms/two-pointers.md": "Two pointers in Python, C++ and Java: pair sums, 3Sum, removing duplicates, container with most water and trapping rain water.",
    # Contest kit and roadmaps
    "cp-kit/README.md": "A competitive programming kit: fast I/O starters for Python and C++, a stress tester, and guides to Python speed and C++ pitfalls.",
    "cp-kit/cheatsheets/bitmask-tricks.md": "Bitmask tricks for competitive programming: subset enumeration, lowest set bit, popcount and common bit manipulation identities.",
    "cp-kit/cheatsheets/constraints-to-complexity.md": "Map competitive programming constraint sizes to target time complexity, with worked examples, Python vs C++ guidance, and memory notes.",
    "cp-kit/cheatsheets/cpp-pitfalls-and-memory.md": "Common C++ mistakes in competitive programming (overflow, undefined behaviour, slow I/O) and how to estimate memory usage against limits.",
    "cp-kit/cheatsheets/cpp-stl-comparators-and-pbds.md": "C++ custom comparators and priority queues, plus GNU PBDS ordered sets, duplicate keys, rank queries and multiset alternatives.",
    "cp-kit/cheatsheets/debugging-and-stress-testing.md": "How to debug WA, TLE, RTE and MLE in Python, C++ and Java, run dsa stress against a brute-force solution, and use sanitizers and stderr printing.",
    "cp-kit/cheatsheets/python-cp-speed-guide.md": "How to make Python fast enough for competitive programming: fast input, PyPy, avoiding recursion limits and anti-hash tests.",
    "cp-kit/cheatsheets/string-hashing-guide.md": "String hashing and anti-hash collision avoidance in Python, C++ and Java: rolling hash formulas, double hashing, and randomized bases.",
    "cp-kit/cheatsheets/interactive-problems-guide.md": "Guide to avoiding Idleness Limit Exceeded (IDLE) verdicts in interactive Codeforces/AtCoder problems: stdout flushing, query budgets, and local FIFO/pipe testing.",
    "roadmaps/README.md": "Study roadmaps for DSA and competitive programming: a beginner plan, 30-day interview checklist, pattern guide, interview ladder and CSES ladder.",
    "roadmaps/30-day-interview-plan.md": "A day-by-day 30-day coding interview plan covering arrays, hash maps, pointers, windows, trees, graphs, DP, heaps, and mock revision with direct templates.",
    "roadmaps/cp-cses-ladder.md": "A Codeforces and CSES practice ladder from 800 to 2000+ rating, grouped by topic, with the techniques each stage needs.",
    "roadmaps/interview-ladder.md": "A coding interview practice ladder from easy to hard LeetCode problems, grouped by pattern.",
    "roadmaps/pattern-recognition.md": "How to recognise which algorithm a problem needs: a table of problem clues and constraints mapped to techniques.",
}
