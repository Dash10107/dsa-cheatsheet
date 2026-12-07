# DSA & Competitive Programming Cheatsheet

> Clean, CI-verified Data Structures, Algorithms, and Competitive Programming templates in **Python**, **C++20**, and **Java** — plus a **10-second CLI & VS Code snippet pack** built for freshers, interview prep, and contests.

[![CI](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml)
[![Docs Site](https://img.shields.io/badge/Docs-Handbook%20Site-indigo)](https://dash10107.github.io/dsa-cheatsheet/)
[![PyPI](https://img.shields.io/pypi/v/dsa-cheatsheet?label=PyPI)](https://pypi.org/project/dsa-cheatsheet/)
[![npm](https://img.shields.io/npm/v/dsa-cheatsheet?label=npm)](https://www.npmjs.com/package/dsa-cheatsheet)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Dash10107/dsa-cheatsheet/badge)](https://scorecard.dev/viewer/?uri=github.com/Dash10107/dsa-cheatsheet)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

[Start Here (Freshers)](./docs/start-here.md) · [Docs Site](https://dash10107.github.io/dsa-cheatsheet/) · [CLI & VS Code Setup](#-10-second-setup-cli--vs-code-snippets) · [Core DSA](#core-dsa-start-here) · [Advanced CP](#advanced-cp-codeforces-1500--hard) · [Roadmaps](#study-roadmaps) · [Contributing](./CONTRIBUTING.md)

---

## Where Should I Start?

| If you are… | Go straight here |
| :--- | :--- |
| **A fresher / new to DSA** | Read the **[Start Here (Fresher Guide)](./docs/start-here.md)** → follow the **[4-Week Core DSA](#core-dsa-start-here)** topics + **[Pattern Recognition Guide](./roadmaps/pattern-recognition.md)** |
| **Entering a contest today** | Run `dsa setup` + `dsa new` + `dsa run` below → type `cpq`, `sl`, `dsu`, `compress` + `Tab` inside VS Code |
| **Solving Hard / CF 1500+** | Jump to **[Advanced CP Templates](#advanced-cp-codeforces-1500--hard)**, **[CP Battle Kit](#competitive-programming-battle-kit)**, and **[All 30+ Snippets](./docs/snippets-reference.md)** |

---

## ⚡ 10-Second Setup (CLI + VS Code Snippets)

Zero external dependencies. Works on **macOS, Windows, and Linux** in **VS Code, Cursor, and Windsurf** — never overwrites your personal snippets.

```bash
# Option 1 — Python
pip install dsa-cheatsheet
dsa setup

# Option 2 — Node.js (no global install needed)
npx dsa-cheatsheet setup
```

### Only 3 Commands to Remember for Every Contest

```bash
# 1. One-time editor setup (installs VS Code / Cursor / Windsurf abbreviations)
dsa setup

# 2. Scaffold a contest folder (A..D with fast I/O + input.txt)
dsa new round-1 A B C D --lang py       # or --lang cpp / --lang java

# 3. Compile (C++/Java), run with input.txt, time in ms, and auto-check expected.txt
dsa run round-1/A.py
```

<details>
<summary><strong>More CLI commands (get, search, stress, doctor) &amp; installing directly from GitHub</strong></summary>

```bash
# Copy any clean template straight to clipboard (no main() boilerplate)
dsa search xor
dsa get sl --lang py --copy
dsa get bit --lang cpp --copy

# Check compilers & editor paths / run stress tester / remove snippets cleanly
dsa doctor
dsa stress --gen gen.py --brute brute.py --sol sol.py -n 300
dsa snippets uninstall

# Install straight from GitHub (before a PyPI/npm release or for bleeding-edge main):
pip install "git+https://github.com/Dash10107/dsa-cheatsheet.git"
npx github:Dash10107/dsa-cheatsheet setup
```

</details>

### Most-Used VS Code Abbreviations (type prefix + `Tab`)

| Trigger | Inserts | Why freshers love it |
| :--- | :--- | :--- |
| `cpq` | Fast I/O contest starter | Cursor lands inside `solve()`; prevents slow I/O TLEs |
| `sl` | Pure-Python `SortedList` / C++ `OrderedMultiset` | Replaces `std::multiset` in Python on Codeforces (zero third-party imports) |
| `compress` | Coordinate Compression | Shrinks values up to $\pm 10^{18}$ into dense `0..U-1` indices |
| `dsu` | Disjoint Set Union (Union-Find) | Path compression + $O(1)$ component size |
| `bit` / `seg` | Fenwick Tree / Segment Tree | Range queries & updates without off-by-one bugs |
| `fact` | Modular `fact` + `inv_fact` + `nCr` | $O(1)$ combinations modulo $10^9 + 7$ |

> Prefer only `dsa-*` triggers (`dsa-sl`, `dsa-dsu`, …)? Run `dsa setup --prefix-only`.
> Full guides: **[CLI & VS Code Guide](./docs/cli.md)** · **[All 30+ Snippets Reference](./docs/snippets-reference.md)** · **[PyPI / npm README](./PACKAGE_README.md)**

---

## Core DSA (Start Here)

Master these first for college courses, SWE internships/interviews, and Codeforces Div 3/4.

### Core Data Structures

| Topic | Key Operations & Use Cases | Templates |
| :--- | :--- | :--- |
| [Arrays](./data-structures/arrays/) | Random access, Kadane's, difference arrays, in-place transforms | [Py](./data-structures/arrays/template.py) · [C++](./data-structures/arrays/template.cpp) · [Java](./data-structures/arrays/Template.java) |
| [Strings](./data-structures/strings/) | Frequency maps, palindromes, sliding character windows | [Py](./data-structures/strings/template.py) · [C++](./data-structures/strings/template.cpp) · [Java](./data-structures/strings/Template.java) |
| [HashMap](./data-structures/hashmap/) | $O(1)$ average lookup, counting, prefix maps | [Py](./data-structures/hashmap/template.py) · [C++](./data-structures/hashmap/template.cpp) · [Java](./data-structures/hashmap/Template.java) |
| [Linked List](./data-structures/linked-list/) | Dummy head, Floyd's cycle detection, in-place reversal, LRU/LFU | [Py](./data-structures/linked-list/template.py) · [C++](./data-structures/linked-list/template.cpp) · [Java](./data-structures/linked-list/Template.java) |
| [Stack](./data-structures/stack/) | Expression parsing, balanced brackets, DFS emulation | [Py](./data-structures/stack/template.py) · [C++](./data-structures/stack/template.cpp) · [Java](./data-structures/stack/Template.java) |
| [Queue](./data-structures/queue/) | FIFO buffering, level-order traversal, deque | [Py](./data-structures/queue/template.py) · [C++](./data-structures/queue/template.cpp) · [Java](./data-structures/queue/Template.java) |
| [Binary Tree](./data-structures/binary-tree/) | DFS/BFS traversals, depth, diameter, path sums | [Py](./data-structures/binary-tree/template.py) · [C++](./data-structures/binary-tree/template.cpp) · [Java](./data-structures/binary-tree/Template.java) |
| [Binary Search Tree](./data-structures/bst/) | Ordered search, successor/predecessor, validation | [Py](./data-structures/bst/template.py) · [C++](./data-structures/bst/template.cpp) · [Java](./data-structures/bst/Template.java) |
| [Heap / Priority Queue](./data-structures/heap/) | Top-$K$, streaming median, regret greedy scheduling | [Py](./data-structures/heap/template.py) · [C++](./data-structures/heap/template.cpp) · [Java](./data-structures/heap/Template.java) |
| [Disjoint Set (DSU)](./data-structures/disjoint-set/) | Connectivity, $O(1)$ size, Weighted/Potential DSU, Rollback DSU | [Py](./data-structures/disjoint-set/template.py) · [Adv Py](./data-structures/disjoint-set/advanced_dsu.py) · [C++](./data-structures/disjoint-set/template.cpp) · [Adv C++](./data-structures/disjoint-set/advanced_dsu.cpp) · [Java](./data-structures/disjoint-set/Template.java) |

### Core Algorithms & Patterns

| Pattern | Typical Time | Key Techniques | Templates |
| :--- | :--- | :--- | :--- |
| [Two Pointers](./algorithms/two-pointers/) | $O(N)$ | Sorted pairs, partitioning, deduplication | [Py](./algorithms/two-pointers/template.py) · [C++](./algorithms/two-pointers/template.cpp) · [Java](./algorithms/two-pointers/Template.java) |
| [Prefix Sum](./algorithms/prefix-sum/) | $O(1)$ query | 1D/2D range sums, subarray sum equals $K$ | [Py](./algorithms/prefix-sum/template.py) · [C++](./algorithms/prefix-sum/template.cpp) · [Java](./algorithms/prefix-sum/Template.java) |
| [Sliding Window](./algorithms/sliding-window/) | $O(N)$ / $O(N \log K)$ | Fixed/variable window, Dual-Heap Median & L1 Cost, MEX | [Py](./algorithms/sliding-window/template.py) · [Adv Py](./algorithms/sliding-window/advanced_window.py) · [C++](./algorithms/sliding-window/template.cpp) · [Adv C++](./algorithms/sliding-window/advanced_window.cpp) · [Java](./algorithms/sliding-window/Template.java) |
| [Binary Search](./algorithms/binary-search/) | $O(\log N)$ | Sorted lookup, `first_true`/`last_true` on answer, Real BS, Ternary Search | [Py](./algorithms/binary-search/template.py) · [Adv Py](./algorithms/binary-search/advanced_bs.py) · [C++](./algorithms/binary-search/template.cpp) · [Adv C++](./algorithms/binary-search/advanced_bs.cpp) · [Java](./algorithms/binary-search/Template.java) |
| [Monotonic Stack](./algorithms/monotonic-stack/) | $O(N)$ | Next greater/smaller, histogram area, span | [Py](./algorithms/monotonic-stack/template.py) · [C++](./algorithms/monotonic-stack/template.cpp) · [Java](./algorithms/monotonic-stack/Template.java) |
| [Monotonic Queue](./algorithms/monotonic-queue/) | $O(N)$ | Sliding window min/max, DP optimization | [Py](./algorithms/monotonic-queue/template.py) · [C++](./algorithms/monotonic-queue/template.cpp) · [Java](./algorithms/monotonic-queue/Template.java) |
| [DFS & BFS](./algorithms/dfs-bfs/) | $O(V + E)$ | Graph/grid traversal, shortest unweighted path | [Py](./algorithms/dfs-bfs/template.py) · [C++](./algorithms/dfs-bfs/template.cpp) · [Java](./algorithms/dfs-bfs/Template.java) |
| [Greedy](./algorithms/greedy/) | $O(N \log N)$ | Intervals, scheduling, local-to-global choices | [Py](./algorithms/greedy/template.py) · [C++](./algorithms/greedy/template.cpp) · [Java](./algorithms/greedy/Template.java) |
| [Backtracking](./algorithms/backtracking/) | Exponential | Permutations, subsets, constraint search | [Py](./algorithms/backtracking/template.py) · [C++](./algorithms/backtracking/template.cpp) · [Java](./algorithms/backtracking/Template.java) |
| [Divide & Conquer](./algorithms/divide-and-conquer/) | $O(N \log N)$ | Merge sort, quick sort, max subarray | [Py](./algorithms/divide-and-conquer/template.py) · [C++](./algorithms/divide-and-conquer/template.cpp) · [Java](./algorithms/divide-and-conquer/Template.java) |
| [Dynamic Programming](./algorithms/dp/) | $O(N)$–$O(N \cdot 2^N)$ | 1D/2D, $O(N \log N)$ LIS, Knapsack (0/1, Unbounded, Bounded), Bitmask, Digit, Interval | [Py](./algorithms/dp/template.py) · [Adv Py](./algorithms/dp/advanced_dp.py) · [C++](./algorithms/dp/template.cpp) · [Adv C++](./algorithms/dp/advanced_dp.cpp) · [Java](./algorithms/dp/Template.java) |

---

## Advanced CP (Codeforces 1500+ / Hard)

Come back to these once the Core DSA tables above feel comfortable — every template is stress-tested against brute-force references in CI.

| Topic | Key Techniques | Templates |
| :--- | :--- | :--- |
| [SortedList / OrderedMultiset](./data-structures/sorted-list/) | Pure-Python sqrt-bucketed `SortedList` (for Codeforces) + C++20 PBDS `OrderedMultiset` | [Py](./data-structures/sorted-list/template.py) · [C++](./data-structures/sorted-list/template.cpp) |
| [Trie & Binary XOR Trie](./data-structures/trie/) | Multiplicity prefix trie + flat-array Binary XOR Trie with deletion | [Py](./data-structures/trie/template.py) · [C++](./data-structures/trie/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/12) |
| [Sparse Table](./data-structures/sparse-table/) | $O(1)$ static RMQ / GCD / bitwise AND-OR, $O(\log N)$ associative | [Py](./data-structures/sparse-table/template.py) · [C++](./data-structures/sparse-table/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/13) |
| [Fenwick Tree (BIT)](./data-structures/fenwick-tree/) | Point BIT + `lower_bound`, Dual-BIT `RangeFenwick`, `XorFenwick` | [Py](./data-structures/fenwick-tree/template.py) · [C++](./data-structures/fenwick-tree/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/14) |
| [Segment Tree & Lazy Prop](./data-structures/segment-tree/) | Bottom-up non-commutative Monoid SegTree + `range_add`/`range_assign` Lazy SegTree | [Py](./data-structures/segment-tree/template.py) · [C++](./data-structures/segment-tree/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/15) |
| [Graphs](./algorithms/graphs/) | Dijkstra, 0-1 BFS, Bellman-Ford + Negative Cycle, Floyd, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges | [Py](./algorithms/graphs/template.py) · [C++](./algorithms/graphs/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/24) |
| [Trees](./algorithms/trees/) | Transposed Binary Lifting LCA, Euler Tour, Double-BFS Diameter, Rerooting DP, Small-to-Large Merging | [Py](./algorithms/trees/template.py) · [C++](./algorithms/trees/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/25) |
| [String Algorithms](./algorithms/string-algorithms/) | KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher's Palindromes | [Py](./algorithms/string-algorithms/template.py) · [C++](./algorithms/string-algorithms/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/26) |
| [Sqrt Decomposition & Mo's](./algorithms/sqrt-decomposition/) | Block Decomposition, Step-Size Bucketing, Serpentine Mo's Algorithm | [Py](./algorithms/sqrt-decomposition/template.py) · [C++](./algorithms/sqrt-decomposition/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/27) |
| [Network Flow & 2-SAT](./algorithms/flow-and-2sat/) | Dinic's Max Flow & Min Cut (current-arc opt), Iterative-SCC 2-SAT | [Py](./algorithms/flow-and-2sat/template.py) · [C++](./algorithms/flow-and-2sat/template.cpp) · [Java (open)](https://github.com/Dash10107/dsa-cheatsheet/issues/34) |

---

## Study Roadmaps, CP Battle Kit & Utilities

### Study Roadmaps
- [Start Here — Fresher & First-Year Guide](./docs/start-here.md) (4-week plan + top 6 beginner WA/TLE fixes)
- [Pattern Recognition Decision Matrix](./roadmaps/pattern-recognition.md) (*"When you see X → use Y"*)
- [Curated Interview Ladder (Easy → Hard)](./roadmaps/interview-ladder.md)
- [Competitive Programming & CSES Progression (CF 800 → 2000+)](./roadmaps/cp-cses-ladder.md)

### Competitive Programming Battle Kit
- [`cp-kit/`](./cp-kit/) — Contest-ready starters & speed guides:
  - [Python / PyPy3 Fast I/O Starter](./cp-kit/templates/starter_fast_io.py) · [C++20 Starter](./cp-kit/templates/starter_cpp20.cpp) · [Automated Differential Stress Tester](./cp-kit/debugging/stress_test.py)
  - [Python-in-CP Speed Guide](./cp-kit/cheatsheets/python-cp-speed-guide.md) · [C++ Pitfalls & Memory Budget Guide](./cp-kit/cheatsheets/cpp-pitfalls-and-memory.md) · [Bitmask Tricks](./cp-kit/cheatsheets/bitmask-tricks.md)

### Utilities
- [Utilities Overview](./utils/):
  - **Coordinate Compression & Helpers:** [`coord_compress.py`](./utils/coord_compress.py) / [`coord_compress.cpp`](./utils/coord_compress.cpp), [`array_utils.py`](./utils/array_utils.py), [`bit_utils.py`](./utils/bit_utils.py)
  - **Number Theory & Combinatorics:** [`number_theory.py`](./utils/number_theory.py) (`SieveSPF`, `ModComb`, `crt_general`), [`combinatorics.py`](./utils/combinatorics.py), [`fast_mod_exp.py`](./utils/fast_mod_exp.py), [`gcd_lcm.py`](./utils/gcd_lcm.py)
  - **Linear Algebra & Geometry:** [`matrix_expo.py`](./utils/matrix_expo.py), [`geometry.py`](./utils/geometry.py), [`math_kit.cpp`](./utils/math_kit.cpp)

---

## Constraints-to-Complexity Cheat Sheet

Use $N$ to rule out TLE solutions immediately (~$10^8$ ops/sec in C++, ~$10^7$ in PyPy/Java):

| Input Size $N$ | Target Complexity | Typical Patterns |
| :--- | :--- | :--- |
| $N \le 12$ | $O(N!)$ | Backtracking, permutations |
| $N \le 20$ | $O(2^N \cdot N)$ | Bitmask DP, subset enumeration, meet-in-the-middle |
| $N \le 500$ | $O(N^3)$ | Floyd-Warshall, interval DP, matrix multiplication |
| $N \le 5{,}000$ | $O(N^2)$ | 2D DP, quadratic graph/pair checks |
| $N \le 2 \cdot 10^5$ | $O(N \log N)$ or $O(N)$ | Sorting, Binary Search, Heap, DSU, Sliding Window, SegTree/BIT, LCA |
| $N \le 10^7$ | $O(N)$ | Linear scan, Linear Sieve, Two Pointers, Prefix Sum |
| $N \ge 10^9$ | $O(\log N)$ or $O(\sqrt{N})$ | Binary Search on Answer, Fast Exponentiation, Matrix Expo, Digit DP |

---

## Contributing & Local Verification

```bash
git clone https://github.com/Dash10107/dsa-cheatsheet.git
cd dsa-cheatsheet
make check   # verifies Python, C++20, Java 21, links, registry, and pytest
```

First-time open-source contributors are welcome — look for [`good first issue`](https://github.com/Dash10107/dsa-cheatsheet/labels/good%20first%20issue) Java port tickets! See [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`ROADMAP.md`](./ROADMAP.md), and [`SECURITY.md`](./SECURITY.md).

## License

MIT — see [`LICENSE`](./LICENSE) and [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).
