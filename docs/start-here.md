# Start Here — Fresher & First-Year Guide

New to Data Structures, Algorithms, LeetCode, or Codeforces? **You don't need to read everything in this repository.** Start with the 3 steps below and ignore the advanced topics until you're ready.

---

## Step 1 — Pick One Language (Don't Overthink It)

| Language | Best For | Why It Works Here |
| :--- | :--- | :--- |
| **Python** | Fastest to learn, interviews, beginners | Easiest syntax. Our [`SortedList`](../data-structures/sorted-list/template.py) and fast I/O templates fix the classic Codeforces TLE/multiset headaches. |
| **C++20** | Competitive programming (Codeforces, ICPC) | Fastest runtime ($10^8$ ops/sec). Our starter includes `int64_t` conventions and anti-hack `CustomHash`. |
| **Java** | College coursework & SWE interviews | Strong standard library. Our CLI scaffolds `FastScanner` instead of slow `Scanner`. |

> **Rule of thumb:** Pick the language you already know best. Switching languages later is easy; building problem-solving habits is what matters.

---

## Step 2 — Set up your editor

- **In VS Code (1 click):** Install [**DSA Templates**](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) from the Extensions sidebar (or press `Ctrl+P` / `Cmd+P` and run `ext install dash10107.dsa-templates`).
- **Or install the zero-dependency CLI (`dsa-templates`)** — works on **macOS, Windows, and Linux** in **VS Code, Cursor, and Windsurf**, and adds `dsa new` + `dsa run`:

```bash
# Python users
pip install dsa-templates
dsa init   # or `dsa setup` for snippets only

# Node.js users (no global install needed)
npx dsa-templates init   # or `npx dsa-templates setup` for snippets only
```

You only need **3 commands** for every new contest or practice session:

```bash
# 1. Create a new practice/contest folder with starter files + input.txt
dsa new round-1 A B C --lang py        # use --lang cpp or --lang java if preferred

# 2. Paste sample input into round-1/input.txt
#    (Optional: paste expected output into round-1/expected.txt — if reusing
#     practice-1/ from `dsa init`, update or delete practice-1/expected.txt first)

# 3. Compile (if C++/Java), run against input.txt, time in ms, and auto-check!
dsa run round-1/A.py
```

Inside VS Code, just type a short trigger + **`Tab`** to insert clean boilerplate:

- `cpq` + `Tab` — fast I/O starter (cursor jumps right inside `solve()`)
- `sl` + `Tab` — pure-Python `SortedList` / C++20 `OrderedMultiset`
- `dsu` + `Tab` — Disjoint Set Union (Union-Find)
- `compress` + `Tab` — Coordinate Compression (shrink values up to $\pm 10^{18}$)

See all 10 commands in the [CLI & VS Code Setup Guide](cli.md) or browse every trigger in the [VS Code Snippets Reference](snippets-reference.md).

---

## Step 3 — Follow the 4-Week Core Path

Skip Segment Trees, Dinic's Max Flow, and 2-SAT for now. Master these **core building blocks** first:

| Week | Focus Topics | What You'll Be Able to Solve |
| :--- | :--- | :--- |
| **Week 1** | [Arrays](../data-structures/arrays/), [Strings](../data-structures/strings/), [HashMap](../data-structures/hashmap/), [Two Pointers](../algorithms/two-pointers/), [Prefix Sum](../algorithms/prefix-sum/) | 80% of LeetCode Easy & Codeforces Div 3/4 A–B |
| **Week 2** | [Sliding Window](../algorithms/sliding-window/), [Binary Search](../algorithms/binary-search/), [Stack](../data-structures/stack/), [Queue](../data-structures/queue/), [Monotonic Stack](../algorithms/monotonic-stack/) | Subarray optimization, search-on-answer, next greater element |
| **Week 3** | [Linked List](../data-structures/linked-list/), [Binary Tree](../data-structures/binary-tree/), [DFS & BFS](../algorithms/dfs-bfs/), [Heap](../data-structures/heap/) | Grids, shortest unweighted paths, tree traversals, Top-$K$ |
| **Week 4** | [Greedy](../algorithms/greedy/), [Backtracking](../algorithms/backtracking/), [Dynamic Programming](../algorithms/dp/), [Disjoint Set (DSU)](../data-structures/disjoint-set/) | Intervals, subsets/permutations, classic DP, connected components |

Ready for practice problems? Open:
- **[Pattern Recognition Cheat Sheet](../roadmaps/pattern-recognition.md)** (*"When the problem says X → try Y"*)
- **[Curated Interview Ladder (Easy → Hard)](../roadmaps/interview-ladder.md)**
- **[Codeforces & CSES Ladder (800 → 2000+)](../roadmaps/cp-cses-ladder.md)**

---

## Top 6 Fresher Mistakes (That Cause WA / TLE / RE)

| Mistake | Symptom | Instant Fix |
| :--- | :--- | :--- |
| Using `int` in C++ for sums or products $\ge 2 \cdot 10^9$ | **WA** (silent integer overflow) | Use `int64_t` / `long long` (`dsa new --lang cpp` sets this up; see [C++ Pitfalls Guide](../cp-kit/cheatsheets/cpp-pitfalls-and-memory.md)). |
| Using `input()` in Python or `Scanner` in Java on $N = 2 \cdot 10^5$ | **TLE** on big inputs | Use `dsa new` (`sys.stdin.buffer` in Python, `FastScanner` in Java). |
| Importing `sortedcontainers` on Codeforces in Python | **RE** (`ModuleNotFoundError`) | Type `sl` + `Tab` (or `dsa get sl --lang py`) for our zero-dependency pure-Python `SortedList`. |
| Using plain `unordered_map` in C++ or `dict[int]` in Python on Codeforces | **TLE** (anti-hash hack tests) | Use `CustomHash` (C++) or randomized XOR key (Python) — both included in `dsa new`. |
| Deep recursion ($N = 2 \cdot 10^5$) in Python DFS | **RE** (`RecursionError`) | Use iterative DFS/BFS or our `@bootstrap` decorator in [Python Speed Guide](../cp-kit/cheatsheets/python-cp-speed-guide.md). |
| Submitting without testing sample edge cases locally | **WA** on Test 1 | Paste sample into `input.txt` and run `dsa run A.py` — checks output & ms runtime automatically. |

---

## Plain-English Repo Map

You never need to dig through hidden config or CI folders. Here is everything that matters:

| Folder | What's Inside |
| :--- | :--- |
| `data-structures/` | One folder per data structure, each with a concise `README.md` + Python, C++20, and Java templates. |
| `algorithms/` | One folder per algorithm pattern (Sliding Window, Binary Search, DP, Graphs, Trees, …). |
| `roadmaps/` | Study ladders and the *"When you see X → use Y"* pattern decision guide. |
| `cp-kit/` | Fast I/O starters, stress tester, and Python/C++ speed & memory cheat sheets. |
| `utils/` | Ready-to-use helpers (Coordinate Compression, Number Theory, Combinatorics, Geometry). |
| `docs/` | Guides behind the searchable handbook site: https://dash10107.github.io/dsa-cheatsheet/. |
