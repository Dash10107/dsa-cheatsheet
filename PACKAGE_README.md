# dsa-templates

Official PyPI & npm CLI for **[`Dash10107/dsa-cheatsheet`](https://github.com/Dash10107/dsa-cheatsheet)** — zero-dependency CLI & VS Code snippet installer for clean, CI-verified **Data Structures, Algorithms, and Competitive Programming templates** in **Python**, **C++20**, and **Java**, designed so freshers, first-year engineers, and contest regulars can go from zero to contest-ready in **10 seconds**.

- **Fresher Start-Here Guide:** https://dash10107.github.io/dsa-cheatsheet/start-here/
- **Interactive Handbook Docs:** https://dash10107.github.io/dsa-cheatsheet/
- **Full CLI & Snippets Docs:** https://dash10107.github.io/dsa-cheatsheet/cli/
- **GitHub Repository:** https://github.com/Dash10107/dsa-cheatsheet

---

## Install (Zero External Dependencies)

### Python (`pip` / `uvx`)

```bash
pip install dsa-templates
# or run without installing globally:
uvx dsa-templates setup
```

### Node.js (`npx` / `npm`)

```bash
npx dsa-templates setup
# or install globally to get the short `dsa` command everywhere:
npm install -g dsa-templates
```

---

## 3 Commands to Know (30-Second Contest Workflow)

```bash
# 1. Install VS Code / Cursor / Windsurf snippets automatically (never touches your personal snippets!)
dsa setup

# 2. Scaffold a contest folder (A.py..D.py + input.txt; also supports --lang cpp or --lang java)
dsa new round-1 A B C D --lang py

# 3. Compile (if C++/Java), run against input.txt, time in ms, and auto-diff expected.txt
dsa run round-1/A.py
```

---

## Why Freshers & Beginners Love It

- **No manual VS Code JSON editing:** Auto-detects VS Code, Cursor, Windsurf, and Insiders on macOS, Windows, and Linux.
- **No forgotten compiler flags:** `dsa run A.cpp` compiles with `-std=c++20 -O2 -Wall -Wextra -DLOCAL` automatically.
- **Instant TLE & WA checks:** Prints elapsed runtime in milliseconds, stops infinite loops (`--timeout`), and diffs `expected.txt` if present.
- **Fixes classic contest pitfalls:** Ships pure-Python `SortedList` (no `sortedcontainers` needed on Codeforces), `CoordinateCompressor`, `CustomHash` anti-hack protection, and Java `FastScanner`.

---

## All 9 CLI Commands (Identical in Python & Node)

| Command | What It Does | Example |
| :--- | :--- | :--- |
| `dsa setup` | Auto-detects VS Code, Cursor, Windsurf, or Insiders (or `--editor local` for `.vscode/`) and installs sidecar snippet packs without touching personal snippets | `dsa setup --lang py` |
| `dsa new` | Creates a contest workspace (`A..D` starter files + `input.txt`, optional `--fast` Python bulk I/O or `--stress` tester) | `dsa new cf-999 A B C D --lang cpp --stress` |
| `dsa run` | Compiles (C++20 `-O2 -DLOCAL` / Java) and runs a solution against sibling `input.txt`, prints elapsed time in ms, and diffs against `expected.txt` if present | `dsa run cf-999/A.cpp` |
| `dsa list` | Lists all 30 templates with their VS Code prefix, short alias, languages, and description | `dsa list data-structure` |
| `dsa search` | Searches templates by keyword, tag, or algorithm name | `dsa search xor` |
| `dsa get` | Prints, copies (`--copy`), or saves (`-o`) clean paste-ready code (smoke tests stripped by default; pass `--full` to keep them) | `dsa get lca --lang py --copy` |
| `dsa snippets` | Granular control: `install`, `uninstall` (removes only `dsa-cheatsheet-*` files), or `path` | `dsa snippets uninstall` |
| `dsa stress` | Runs the bundled differential stress tester comparing `--sol` vs `--brute` on `--gen` random tests | `dsa stress --gen "python3 gen.py" --sol "python3 sol.py" --brute "python3 brute.py"` |
| `dsa doctor` | Checks `python3`, `pypy3`, `g++`, `javac`, `node`, detected editors, and installed snippet packs | `dsa doctor` |

---

## VS Code Snippet Cheat Card (Type Prefix + `Tab`)

Pass `--prefix-only` to `dsa setup` if you prefer only `dsa-*` triggers with zero short-alias collisions.

| Prefix | Short Alias | Inserts | Languages |
| :--- | :--- | :--- | :--- |
| `dsa-cp-quick` | `cpq` | Minimal Fast I/O contest starter (cursor lands in `solve`) | Python, C++20 |
| `dsa-cp` | `cp` | Full Fast I/O starter (Python anti-hack + `@bootstrap` / C++20 `splitmix64` + PBDS) | Python, C++20 |
| `dsa-sl` | `sl` | Pure-Python sqrt-bucketed `SortedList` (no `sortedcontainers` needed!) / C++20 `OrderedMultiset` | Python, C++20 |
| `dsa-compress` | `compress` | 0-indexed `CoordinateCompressor` (maps +/-10^18 into dense ranks) | Python, C++20 |
| `dsa-fact` | `fact` | Precomputed modular `fact`, `inv_fact`, and `O(1)` `nCr` | Python, C++20 |
| `dsa-dsu` | `dsu` | Disjoint Set Union (Union-Find) with `O(1)` component size | Python, C++20, Java |
| `dsa-dsu-adv` | `wdsu` | Weighted (Potential) DSU + undoable `RollbackDSU` | Python, C++20 |
| `dsa-trie` | `trie` | Prefix Trie + flat-array Binary XOR Trie with lazy deletion | Python, C++20 |
| `dsa-sparse` | `sparse` | `O(1)` Static Range Query Sparse Table (`min`, `max`, `gcd`, `&`, `\|`) | Python, C++20 |
| `dsa-bit` | `bit` | 0-indexed `FenwickTree` (`lower_bound`), Dual-BIT `RangeFenwick`, `XorFenwick` | Python, C++20 |
| `dsa-seg` | `seg` | Bottom-up non-commutative `IterativeSegmentTree` + `range_add`/`range_assign` `LazySegmentTree` | Python, C++20 |
| `dsa-graph` | `dijkstra` | Dijkstra, 0-1 BFS, Bellman-Ford negative cycle, Floyd, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges | Python, C++20 |
| `dsa-lca` | `lca` | 100% iterative Transposed Binary Lifting LCA, Euler Tour, Diameter, Rerooting DP, Small-to-Large | Python, C++20 |
| `dsa-kmp` | `kmp` | KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher's `O(N)` palindromes | Python, C++20 |
| `dsa-mo` | `mo` | Block Decomposition, Step-Size Bucketing, Serpentine Mo's Algorithm | Python, C++20 |
| `dsa-dinic` | `dinic` | Dinic's Max Flow / Min Cut (current-arc opt) + Iterative-SCC 2-SAT | Python, C++20 |

Browse all 30+ templates, complexity tables, pitfalls, and curated Easy -> Hard / CSES ladders on the live handbook site:
**https://dash10107.github.io/dsa-cheatsheet/**

---

## License

MIT — see https://github.com/Dash10107/dsa-cheatsheet/blob/main/LICENSE.
