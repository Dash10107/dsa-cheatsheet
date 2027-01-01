# Competitive Programming & CSES Progression Ladder (CF 800 → 2000+)

A structured training roadmap combining **Codeforces EDU**, **CP-31**, and **CSES Problem Set** milestones—focused on the exact techniques that move your contest rating cleanly without grinding random problems.

---

## Stage 1 — Foundations (CF 800–1200)
**Goal:** Fast, bug-free implementation, greedy intuition, prefix sums, sorting, and basic number theory.
- **Core Skills:** Fast I/O (`cp-kit`), Prefix Sums, Two Pointers, Greedy exchange arguments, GCD/LCM, Sieve of Eratosthenes.
- **CSES Milestones:**
  - Sorting & Searching: Distinct Numbers, Apartments, Ferris Wheel, Concert Tickets, Restaurant Customers, Movie Festival, Stick Lengths.
- **Practice:** CP-31 800–1100 sheets + regular Div. 3 / Div. 4 virtuals.

## Stage 2 — Search, Graphs & Core DP (CF 1200–1500)
**Goal:** Turn every monotonic check into Binary Search on Answer, master BFS/DFS/DSU, and solve standard 1D/2D DP cleanly.
- **Core Skills:**
  - `first_true` / `last_true` + Fixed-Iteration Real Binary Search (CF EDU Binary Search Steps 1–3: *Packing Rectangles*, *Ropes*, *Very Easy Task*, *Cows in Stalls*, *Get Together*, *Splitting an Array*)
  - Standard DP (CSES: *Dice Combinations*, *Minimizing Coins*, *Coin Combinations I/II*, *Removing Digits*, *Grid Paths*, *Book Shop*, *Array Description*, *Edit Distance*, *Longest Common Subsequence*, *Increasing Subsequence*)
  - Graph Traversal & DSU (CF EDU DSU + CSES: *Building Roads*, *Message Route*, *Monsters*, *Course Schedule*)

## Stage 3 — Shortest Paths, Trees & Range Queries (CF 1500–1800)
**Goal:** Master contest workhorses that decide Div. 2 C/D and Div. 3 E/F.
- **Core Skills:**
  - **Graphs:** Dijkstra (*Shortest Routes I*, CF 20C), Floyd-Warshall (*Shortest Routes II*), Bellman-Ford Negative Cycle (*Cycle Finding*), 0-1 BFS, Topological DP (*Game Routes*, *Longest Flight Route*).
  - **Trees:** Tree Diameter & Distances I/II (Rerooting DP), Transposed Binary Lifting LCA (*Company Queries I/II*, *Distance Queries*), Euler Tour (*Subtree Queries*).
  - **Range Queries:** Sparse Table (*Static Range Minimum Queries*), Fenwick Tree / Dual-BIT (*Dynamic Range Sum*, *Range Update Queries*), Iterative & Lazy Segment Tree (*Dynamic Range Minimum*, *Range Updates and Sums*).
  - **Math:** Precomputed `ModComb` (`fact`/`inv_fact`), Linear Sieve + SPF, Matrix Exponentiation.

## Stage 4 — Expert → Candidate Master Toolkit (CF 1800–2100+)
**Goal:** Handle Div. 2 D/E and LeetCode Hard contest problems confidently.
- **Core Skills:**
  - **Advanced Trees:** Small-to-Large Merging (*CSES Distinct Colors*, CF 600E), Euler Tour + XOR BIT + LCA.
  - **Advanced DP:** Bitmask DP (*CSES Elevator Rides*, *Counting Tilings*), Digit DP (*CSES Counting Numbers*), Interval DP (*Removal Game*, *Rectangle Cutting*), SOS DP.
  - **Strings:** KMP, Z-Algorithm (*CSES String Matching*, CF 126B), Anti-Hack Double Rolling Hash (CF 271D), Manacher (*CSES Longest Palindrome*).
  - **Graph Decomposition:** Tarjan SCC (*CSES Planets and Kingdoms*), Bridges & Articulation Points, Functional Graph Cycles (*CSES Planets Cycles*).
  - **Sqrt Techniques:** Step-Size Bucketing (CF 103D, LC 3655), Mo's Algorithm with serpentine sort (CF 86D, CF 617E).
  - **Contest Habit:** Always keep a brute-force stress tester (`cp-kit/debugging/stress_test.py`) ready to catch subtle WA edge cases in under 2 minutes!


## CSES Topic-to-Template Quick Mapping

Stuck on a CSES category? Start from the matching template folder below, then come back to the stage that covers it above.

| CSES category | Start with | Snippet prefixes | Typical first problems |
| --- | --- | --- | --- |
| Introductory Problems | [`cp-kit/`](../cp-kit/), [`utils/`](../utils/) | `cp` | Weird Algorithm, Missing Number, Number Spiral |
| Sorting and Searching | [`algorithms/binary-search/`](../algorithms/binary-search/), [`algorithms/two-pointers/`](../algorithms/two-pointers/), [`algorithms/prefix-sum/`](../algorithms/prefix-sum/) | `bs`, `tp`, `pref` | Distinct Numbers, Apartments, Ferris Wheel, Movie Festival |
| Dynamic Programming | [`algorithms/dp/`](../algorithms/dp/) | `dp` | Dice Combinations, Minimizing Coins, Grid Paths, Book Shop |
| Graph Algorithms | [`algorithms/graphs/`](../algorithms/graphs/), [`data-structures/disjoint-set/`](../data-structures/disjoint-set/) | `dijkstra`, `dfsbfs`, `dsu` | Building Roads, Message Route, Monsters, Course Schedule |
| Range Queries | [`data-structures/segment-tree/`](../data-structures/segment-tree/), [`data-structures/fenwick-tree/`](../data-structures/fenwick-tree/), [`data-structures/sparse-table/`](../data-structures/sparse-table/) | `seg`, `bit`, `sparse` | Static Range Minimum Queries, Dynamic Range Sum Queries |
| Tree Algorithms | [`algorithms/trees/`](../algorithms/trees/) | `lca`, `hld` | Tree Diameter, Tree Distances I, Company Queries I |
| Mathematics | [`utils/`](../utils/) | `nt`, `fact` | Exponentiation, Counting Divisors, Common Divisors |
| String Algorithms | [`algorithms/string-algorithms/`](../algorithms/string-algorithms/) | `kmp` | Finding Borders, Finding Periods, String Matching, Word Combinations |
| Advanced Techniques | [`algorithms/sqrt-decomposition/`](../algorithms/sqrt-decomposition/), [`cp-kit/debugging/stress_test.py`](../cp-kit/debugging/stress_test.py) | `mo` | Meet in the Middle, Hamming Distance |

> Note: Advanced Techniques has no single template folder in this repo — it mixes meet-in-the-middle, Mo's algorithm, and similar tricks. Start from the sqrt-decomposition templates where they fit, and keep the stress tester handy to validate a brute-force version first.istance |
