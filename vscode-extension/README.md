# DSA Templates

Competitive programming & DSA snippets for **Python**, **C++20**, and **Java**. Type a short trigger such as `seg`, `dsu`, `sl`, or `cpq` and press `Tab` to insert a tested template: segment trees, Fenwick trees, union-find, Dijkstra, LCA, KMP, fast I/O contest starters and more.

![DSA Templates demo](https://raw.githubusercontent.com/Dash10107/dsa-cheatsheet/main/docs/images/demo.gif)

The templates come from [dsa-cheatsheet](https://github.com/Dash10107/dsa-cheatsheet). Every C++ and Java template is compiled in CI, and the data structures are tested against brute-force versions. The [documentation site](https://dash10107.github.io/dsa-cheatsheet/) has a page for each topic explaining when to use it, with practice problems.

## Usage

1. **Command Palette (no triggers to memorize):** Press `Cmd+Shift+P` (`Ctrl+Shift+P` on Windows/Linux) and run **`DSA: Search & Insert Template`**. Fuzzy-search any template by name, prefix, or language (your active editor language is prioritized automatically) and press `Enter` to insert it at your cursor.
2. **Inline Triggers:** Open a Python, C++ or Java file, type a short trigger below, and press `Tab` (or pick it from the suggestion list).

| Trigger | Inserts | Languages |
| :--- | :--- | :--- |
| `cpq` | Minimal contest starter with fast input, cursor inside `solve()` | Python, C++ |
| `cp` | Full contest starter (anti-hash helpers, recursion workaround for Python, PBDS for C++) | Python, C++ |
| `sl` | Sorted list (pure Python, no `sortedcontainers`) / ordered multiset (C++ PBDS) | Python, C++ |
| `dsu`, `wdsu` | Disjoint set union; weighted and rollback DSU | Python, C++, Java (`dsu`) |
| `bit` | Fenwick tree (BIT), including range-update and XOR versions | Python, C++ |
| `seg` | Segment tree and lazy segment tree | Python, C++ |
| `sparse` | Sparse table for O(1) range min/max/GCD | Python, C++ |
| `trie` | Prefix trie and binary XOR trie | Python, C++ |
| `dijkstra` | Dijkstra, 0-1 BFS, Bellman-Ford, Floyd-Warshall, topological sort, MST, SCC, bridges | Python, C++ |
| `lca` | LCA with binary lifting, Euler tour, tree diameter, rerooting DP | Python, C++ |
| `kmp` | KMP, Z-function, rolling hash, Manacher's algorithm | Python, C++ |
| `fact`, `nt` | Factorials and nCr modulo a prime, sieve, number theory | Python, C++ |
| `compress` | Coordinate compression | Python, C++ |
| `dinic` | Dinic's max flow / min cut and 2-SAT | Python, C++ |
| `mo` | Sqrt decomposition and Mo's algorithm | Python, C++ |
| `bs`, `sw`, `tp`, `pref` | Binary search, sliding window, two pointers, prefix sums | Python, C++, Java |
| `dp`, `bt`, `heap`, `dfsbfs` | Dynamic programming, backtracking, heaps, DFS/BFS | Python, C++, Java |

Every template also has a longer `dsa-` trigger (for example `dsa-seg`), so you can type `dsa-` to browse them all. The [snippet reference](https://dash10107.github.io/dsa-cheatsheet/snippets-reference/) lists every trigger.

## Command-line tool

The same templates are available from a command-line tool, which can also create contest folders and run your solution against sample input:

```bash
pip install dsa-templates     # or: npm install -g dsa-templates
dsa new round-1 A B C D --lang cpp
dsa run round-1/A.cpp
```

If you previously installed the snippets with `dsa setup`, run `dsa snippets uninstall` so the suggestions don't appear twice.

## About this extension

- Lightweight and zero-dependency: activates lazily only when you run a command, runs nothing in the background, and makes no network requests.
- Found a bug in a template? Please [open an issue](https://github.com/Dash10107/dsa-cheatsheet/issues/new/choose) with a failing input.
- MIT licensed. You can use the templates in contest submissions, projects and courses.
