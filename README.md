# DSA Cheatsheet: Data Structures and Algorithms Templates in Python, C++ and Java

![DSA Cheatsheet — data structure and algorithm templates in Python, C++ and Java](./docs/images/social-preview.png)

Reusable templates for data structures, algorithms and competitive programming, with notes on when to use each one. C++ and Java templates are compiled and run in CI, and the advanced data structures are tested against brute-force versions. A small command-line tool lets you copy any template, install them as VS Code snippets, and set up contest folders.

Use it to prepare for coding interviews, practise on LeetCode, Codeforces and CSES, or keep a reference you trust during a contest.

[![CI](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/dsa-templates?label=PyPI)](https://pypi.org/project/dsa-templates/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/dsa-templates?label=PyPI%20downloads)](https://pepy.tech/projects/dsa-templates)
[![npm](https://img.shields.io/npm/v/dsa-templates?label=npm)](https://www.npmjs.com/package/dsa-templates)
[![npm Downloads](https://img.shields.io/npm/dm/dsa-templates?label=npm%20downloads)](https://npm-stat.com/charts.html?package=dsa-templates)
[![VS Code Marketplace](https://img.shields.io/badge/VS%20Code-Marketplace-007ACC?logo=visualstudiocode)](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

**[Documentation site](https://dash10107.github.io/dsa-cheatsheet/)** · [Beginner guide](./docs/start-here.md) · [CLI guide](./docs/cli.md) · [Snippet reference](./docs/snippets-reference.md) · [Discussions](https://github.com/Dash10107/dsa-cheatsheet/discussions) · [Contributing](./CONTRIBUTING.md)

---

## Contents

- [What's included](#whats-included)
- [Install the CLI and editor snippets](#install-the-cli-and-editor-snippets)
- [Where to start](#where-to-start)
- [Data structures](#data-structures)
- [Algorithms and patterns](#algorithms-and-patterns)
- [Advanced topics for competitive programming](#advanced-topics-for-competitive-programming)
- [Roadmaps, contest kit and utilities](#roadmaps-contest-kit-and-utilities)
- [Choosing complexity from input size](#choosing-complexity-from-input-size)
- [Using these templates](#using-these-templates)
- [Contributing](#contributing)

## What's included

- **30+ topics.** These range from arrays and hash maps to segment trees, LCA, Dinic's max flow and 2-SAT. Each topic folder has a `README.md` covering when to use the technique and practice problems, and most also cover complexity and common mistakes.
- **Templates in three languages.** Python 3, C++20 and Java versions. Some newer advanced topics are still waiting for a Java port.
- **Tests.** CI compiles and runs every C++ and Java template and syntax-checks the Python ones. The advanced data structures and algorithms also have randomised tests against brute-force versions.
- **Library Checker verification.** Nine C++ templates are checked against official [Library Checker test data](./verify/README.md) in CI.
- **Study roadmaps.** A pattern recognition guide ("if the problem says X, try Y"), an interview ladder, and a Codeforces/CSES ladder.
- **A contest kit.** Fast I/O starter files, a stress tester, and guides to Python speed and C++ pitfalls.
- **`dsa-templates`, a CLI on PyPI and npm.** It has no dependencies. It installs the templates as editor snippets and sets up and runs contest folders.

## Install the CLI and editor snippets

You don't need the CLI to use this repository; every template can be opened and copied from GitHub. The CLI and VS Code extension save time if you practise regularly.

- **VS Code Extension (1-click snippets):** Install [**DSA Templates** on the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates), or run `ext install dash10107.dsa-templates` in Quick Open (`Ctrl+P` / `Cmd+P`).
- **CLI (PyPI / npm — snippets + contest folder scaffolding + `dsa run`):**

```bash
# With Python 3.10+
pip install dsa-templates

# Or with Node.js 18+
npm install -g dsa-templates
```

Then:

```bash
dsa setup                          # add snippets to VS Code, Cursor or Windsurf
dsa new round-1 A B C D --lang cpp # create A.cpp to D.cpp and an input.txt
dsa run round-1/A.cpp              # compile, run on input.txt (and compare with expected.txt if present)
dsa get segtree --lang py --copy   # copy a template to the clipboard
```

In your editor, type a trigger such as `dsu`, `seg`, `sl` or `cpq` and press `Tab` to insert that template. The [CLI guide](./docs/cli.md) lists every command, and the [snippet reference](./docs/snippets-reference.md) lists every trigger.

![Illustrated demo: insert a Python starter, scaffold a contest folder, and run a solution](./docs/images/demo.gif)

*Illustrative demo; output values and timing are examples.*

<details>
<summary>Install the latest version from GitHub instead</summary>

```bash
pip install "git+https://github.com/Dash10107/dsa-cheatsheet.git"
npx github:Dash10107/dsa-cheatsheet setup
```

</details>

## Where to start

| If you… | Start with |
| :--- | :--- |
| are new to DSA | The [beginner guide](./docs/start-here.md). It has a four-week plan covering the core topics below, plus the mistakes that most often cause WA and TLE verdicts. |
| are preparing for interviews | The [data structures](#data-structures) and [algorithms](#algorithms-and-patterns) tables, then the [interview ladder](./roadmaps/interview-ladder.md). |
| do Codeforces or CSES regularly | The [advanced topics](#advanced-topics-for-competitive-programming), the [contest kit](./cp-kit/) and the [CF/CSES ladder](./roadmaps/cp-cses-ladder.md). |
| are stuck on a problem | The [pattern recognition guide](./roadmaps/pattern-recognition.md) and the [complexity table](#choosing-complexity-from-input-size) below. |

## Data structures

| Topic | Covers | Templates |
| :--- | :--- | :--- |
| [Arrays](./data-structures/arrays/) | Kadane's algorithm, difference arrays, in-place transforms | [Py](./data-structures/arrays/template.py) · [C++](./data-structures/arrays/template.cpp) · [Java](./data-structures/arrays/Template.java) |
| [Strings](./data-structures/strings/) | Frequency counts, palindromes, character windows | [Py](./data-structures/strings/template.py) · [C++](./data-structures/strings/template.cpp) · [Java](./data-structures/strings/Template.java) |
| [Hash map](./data-structures/hashmap/) | Counting, prefix-sum maps, $O(1)$ average lookup | [Py](./data-structures/hashmap/template.py) · [C++](./data-structures/hashmap/template.cpp) · [Java](./data-structures/hashmap/Template.java) |
| [Linked list](./data-structures/linked-list/) | Dummy head, Floyd's cycle detection, reversal, LRU cache | [Py](./data-structures/linked-list/template.py) · [C++](./data-structures/linked-list/template.cpp) · [Java](./data-structures/linked-list/Template.java) |
| [Stack](./data-structures/stack/) | Bracket matching, expression parsing, iterative DFS | [Py](./data-structures/stack/template.py) · [C++](./data-structures/stack/template.cpp) · [Java](./data-structures/stack/Template.java) |
| [Queue and deque](./data-structures/queue/) | FIFO processing, level-order traversal | [Py](./data-structures/queue/template.py) · [C++](./data-structures/queue/template.cpp) · [Java](./data-structures/queue/Template.java) |
| [Binary tree](./data-structures/binary-tree/) | DFS/BFS traversals, depth, symmetry, maximum path sum | [Py](./data-structures/binary-tree/template.py) · [C++](./data-structures/binary-tree/template.cpp) · [Java](./data-structures/binary-tree/Template.java) |
| [Binary search tree](./data-structures/bst/) | Search, insert, delete, validation, k-th smallest | [Py](./data-structures/bst/template.py) · [C++](./data-structures/bst/template.cpp) · [Java](./data-structures/bst/Template.java) |
| [Heap / priority queue](./data-structures/heap/) | Top-K, running median, scheduling | [Py](./data-structures/heap/template.py) · [C++](./data-structures/heap/template.cpp) · [Java](./data-structures/heap/Template.java) |
| [Disjoint set union (union-find)](./data-structures/disjoint-set/) | Connectivity, component sizes, weighted and rollback DSU | [Py](./data-structures/disjoint-set/template.py) · [Py advanced](./data-structures/disjoint-set/advanced_dsu.py) · [C++](./data-structures/disjoint-set/template.cpp) · [C++ advanced](./data-structures/disjoint-set/advanced_dsu.cpp) · [Java](./data-structures/disjoint-set/Template.java) |

## Algorithms and patterns

| Pattern | Typical time | Covers | Templates |
| :--- | :--- | :--- | :--- |
| [Two pointers](./algorithms/two-pointers/) | $O(N)$ | Pair sums on sorted arrays, partitioning, deduplication | [Py](./algorithms/two-pointers/template.py) · [C++](./algorithms/two-pointers/template.cpp) · [Java](./algorithms/two-pointers/Template.java) |
| [Prefix sum](./algorithms/prefix-sum/) | $O(1)$ per query | 1D/2D range sums, subarray sum equals K | [Py](./algorithms/prefix-sum/template.py) · [C++](./algorithms/prefix-sum/template.cpp) · [Java](./algorithms/prefix-sum/Template.java) |
| [Sliding window](./algorithms/sliding-window/) | $O(N)$ / $O(N \log K)$ | Fixed and variable windows, sliding median, window MEX | [Py](./algorithms/sliding-window/template.py) · [Py advanced](./algorithms/sliding-window/advanced_window.py) · [C++](./algorithms/sliding-window/template.cpp) · [C++ advanced](./algorithms/sliding-window/advanced_window.cpp) · [Java](./algorithms/sliding-window/Template.java) |
| [Binary search](./algorithms/binary-search/) | $O(\log N)$ | Lower/upper bound, binary search on the answer, ternary search | [Py](./algorithms/binary-search/template.py) · [Py advanced](./algorithms/binary-search/advanced_bs.py) · [C++](./algorithms/binary-search/template.cpp) · [C++ advanced](./algorithms/binary-search/advanced_bs.cpp) · [Java](./algorithms/binary-search/Template.java) |
| [Monotonic stack](./algorithms/monotonic-stack/) | $O(N)$ | Next greater/smaller element, largest rectangle in histogram | [Py](./algorithms/monotonic-stack/template.py) · [C++](./algorithms/monotonic-stack/template.cpp) · [Java](./algorithms/monotonic-stack/Template.java) |
| [Monotonic queue](./algorithms/monotonic-queue/) | $O(N)$ | Sliding window minimum/maximum, DP optimisation | [Py](./algorithms/monotonic-queue/template.py) · [C++](./algorithms/monotonic-queue/template.cpp) · [Java](./algorithms/monotonic-queue/Template.java) |
| [DFS and BFS](./algorithms/dfs-bfs/) | $O(V + E)$ | Graph and grid traversal, shortest path in unweighted graphs | [Py](./algorithms/dfs-bfs/template.py) · [C++](./algorithms/dfs-bfs/template.cpp) · [Java](./algorithms/dfs-bfs/Template.java) |
| [Greedy](./algorithms/greedy/) | $O(N \log N)$ | Interval scheduling, exchange arguments | [Py](./algorithms/greedy/template.py) · [C++](./algorithms/greedy/template.cpp) · [Java](./algorithms/greedy/Template.java) |
| [Backtracking](./algorithms/backtracking/) | Exponential | Permutations, subsets, constraint search | [Py](./algorithms/backtracking/template.py) · [C++](./algorithms/backtracking/template.cpp) · [Java](./algorithms/backtracking/Template.java) |
| [Divide and conquer](./algorithms/divide-and-conquer/) | $O(N \log N)$ | Merge sort, quicksort, maximum subarray | [Py](./algorithms/divide-and-conquer/template.py) · [C++](./algorithms/divide-and-conquer/template.cpp) · [Java](./algorithms/divide-and-conquer/Template.java) |
| [Dynamic programming](./algorithms/dp/) | Varies | 1D/2D DP, LIS in $O(N \log N)$, knapsack variants, bitmask, digit and interval DP | [Py](./algorithms/dp/template.py) · [Py advanced](./algorithms/dp/advanced_dp.py) · [C++](./algorithms/dp/template.cpp) · [C++ advanced](./algorithms/dp/advanced_dp.cpp) · [Java](./algorithms/dp/Template.java) |

## Advanced topics for competitive programming

These come up from roughly Codeforces 1500 onwards. Most are available in Python and C++ for now. Where a Java version is missing, the link goes to an open issue, so you can contribute one.

| Topic | Covers | Templates |
| :--- | :--- | :--- |
| [Sorted list / ordered multiset](./data-structures/sorted-list/) | A pure-Python `SortedList` for judges without `sortedcontainers`, C++ PBDS and Java TreeMap ordered multisets | [Py](./data-structures/sorted-list/template.py) · [C++](./data-structures/sorted-list/template.cpp) · [Java](./data-structures/sorted-list/Template.java) |
| [Trie and binary XOR trie](./data-structures/trie/) | Prefix counting, maximum XOR queries, deletion | [Py](./data-structures/trie/template.py) · [C++](./data-structures/trie/template.cpp) · [Java](./data-structures/trie/Template.java) |
| [Sparse table](./data-structures/sparse-table/) | $O(1)$ static range min/max/GCD/AND/OR queries | [Py](./data-structures/sparse-table/template.py) · [C++](./data-structures/sparse-table/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/13) |
| [Fenwick tree (BIT)](./data-structures/fenwick-tree/) | Point update and range sum, range update, `lower_bound` on prefix sums | [Py](./data-structures/fenwick-tree/template.py) · [C++](./data-structures/fenwick-tree/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/14) |
| [Segment tree and lazy propagation](./data-structures/segment-tree/) | Iterative segment tree for any monoid, lazy range add and range assign | [Py](./data-structures/segment-tree/template.py) · [C++](./data-structures/segment-tree/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/15) |
| [Li Chao tree (dynamic CHT)](./data-structures/li-chao-tree/) | Online min/max linear function evaluation without monotonic slopes or queries | [Py](./data-structures/li-chao-tree/template.py) · [C++](./data-structures/li-chao-tree/template.cpp) |
| [Heavy-Light Decomposition (HLD)](./data-structures/heavy-light-decomposition/) | 100% iterative tree path & subtree decomposition (`lca`, `path_ranges`, `subtree_range`) | [Py](./data-structures/heavy-light-decomposition/template.py) · [C++](./data-structures/heavy-light-decomposition/template.cpp) |
| [Graph algorithms](./algorithms/graphs/) | Dijkstra, 0-1 BFS, Bellman-Ford, Floyd-Warshall, topological sort, Kruskal's MST, Tarjan's SCC and bridges | [Py](./algorithms/graphs/template.py) · [C++](./algorithms/graphs/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/24) |
| [Tree algorithms](./algorithms/trees/) | LCA with binary lifting, Euler tour, diameter, rerooting DP, small-to-large merging | [Py](./algorithms/trees/template.py) · [C++](./algorithms/trees/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/25) |
| [String algorithms](./algorithms/string-algorithms/) | KMP, Z-function, double rolling hash, Manacher's algorithm | [Py](./algorithms/string-algorithms/template.py) · [C++](./algorithms/string-algorithms/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/26) |
| [Sqrt decomposition and Mo's algorithm](./algorithms/sqrt-decomposition/) | Block decomposition, offline range queries with Mo's ordering | [Py](./algorithms/sqrt-decomposition/template.py) · [C++](./algorithms/sqrt-decomposition/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/27) |
| [Max flow and 2-SAT](./algorithms/flow-and-2sat/) | Dinic's algorithm, min cut, 2-SAT via SCC | [Py](./algorithms/flow-and-2sat/template.py) · [C++](./algorithms/flow-and-2sat/template.cpp) · [Java: help wanted](https://github.com/Dash10107/dsa-cheatsheet/issues/34) |

## Roadmaps, contest kit and utilities

**Study roadmaps**

- [Beginner guide](./docs/start-here.md): a four-week plan and the most common beginner mistakes
- [Pattern recognition guide](./roadmaps/pattern-recognition.md): which technique to try based on what the problem says
- [Interview ladder](./roadmaps/interview-ladder.md): curated problems from easy to hard
- [Codeforces and CSES ladder](./roadmaps/cp-cses-ladder.md): from 800 to 2000+ rating

**Contest kit** ([`cp-kit/`](./cp-kit/))

- Starter files: [Python fast I/O](./cp-kit/templates/starter_fast_io.py) · [C++20](./cp-kit/templates/starter_cpp20.cpp)
- [Stress tester](./cp-kit/debugging/stress_test.py) that compares your solution against a brute-force one on random inputs
- Guides: [Python speed in CP](./cp-kit/cheatsheets/python-cp-speed-guide.md) · [C++ pitfalls and memory limits](./cp-kit/cheatsheets/cpp-pitfalls-and-memory.md) · [Bitmask tricks](./cp-kit/cheatsheets/bitmask-tricks.md)

**Utilities** ([`utils/`](./utils/))

- Coordinate compression: [Python](./utils/coord_compress.py) · [C++](./utils/coord_compress.cpp)
- Number theory: [sieve, modular combinatorics, CRT](./utils/number_theory.py) · [combinatorics](./utils/combinatorics.py) · [fast modular exponentiation](./utils/fast_mod_exp.py) · [GCD/LCM](./utils/gcd_lcm.py)
- [Matrix exponentiation](./utils/matrix_expo.py) · [2D geometry](./utils/geometry.py) · [C++ math kit](./utils/math_kit.cpp) · [array helpers](./utils/array_utils.py) · [bit helpers](./utils/bit_utils.py)

## Choosing complexity from input size

A rough guide, assuming about $10^8$ simple operations per second in C++ and $10^7$ in Python or Java:

| Input size $N$ | Target complexity | Typical techniques |
| :--- | :--- | :--- |
| $N \le 12$ | $O(N!)$ | Backtracking, permutations |
| $N \le 20$ | $O(2^N \cdot N)$ | Bitmask DP, subset enumeration, meet in the middle |
| $N \le 500$ | $O(N^3)$ | Floyd-Warshall, interval DP |
| $N \le 5000$ | $O(N^2)$ | 2D DP, checking all pairs |
| $N \le 2 \cdot 10^5$ | $O(N \log N)$ | Sorting, binary search, heaps, DSU, segment tree, Fenwick tree |
| $N \le 10^7$ | $O(N)$ | Linear scan, two pointers, prefix sums, linear sieve |
| $N \ge 10^9$ | $O(\log N)$ or $O(\sqrt N)$ | Binary search on the answer, fast exponentiation, matrix exponentiation |

## Using these templates

- **License.** Everything here is [MIT-licensed](./LICENSE): you can use and modify the code in your solutions, projects, notes or courses. The MIT license asks that copies of substantial portions keep its copyright and permission notice.
- **Contest rules.** Most judges, including Codeforces, allow code that you wrote, or that was publicly available, before the contest started. Rules differ between platforms and events, so check the rules of the contest you are entering.
- **Understand the code before you rely on it.** Each topic README explains the idea and its edge cases. Knowing why a template works matters more than having it, especially in interviews, where you will usually be writing it from memory.
- **What the CLI changes on your machine.** `dsa setup` writes three snippet files named `dsa-cheatsheet-*.code-snippets` to your editor's snippet folder, overwriting earlier copies of those files. Your other snippet files are never touched, so keep your own snippets in a differently named file. `dsa snippets uninstall` deletes only those three files. The CLI has no dependencies and makes no network requests.

Found a wrong answer, an overflow or a missing edge case? Please [open an issue](https://github.com/Dash10107/dsa-cheatsheet/issues/new/choose) with a failing input. To report a security issue, see [SECURITY.md](./SECURITY.md).

## Contributing

Contributions are welcome: bug fixes, unit tests, clearer explanations, Library Checker verifications, and Java ports. Pick any unassigned [`good first issue`](https://github.com/Dash10107/dsa-cheatsheet/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22+no%3Aassignee) and comment **`/take`** to have the bot assign it to you automatically — or ask a question in [Discussions](https://github.com/Dash10107/dsa-cheatsheet/discussions).

```bash
git clone https://github.com/Dash10107/dsa-cheatsheet.git
cd dsa-cheatsheet
make check   # runs Python tests, compiles C++20 and Java, and checks links
```

[CONTRIBUTING.md](./CONTRIBUTING.md) describes the expected folder layout and quality checklist. The [roadmap](./ROADMAP.md) lists what's planned.

### Contributors

[![Contributors](https://contrib.rocks/image?repo=Dash10107/dsa-cheatsheet)](https://github.com/Dash10107/dsa-cheatsheet/graphs/contributors)

## License

[MIT](./LICENSE). See also [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).
