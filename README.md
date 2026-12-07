# DSA & Competitive Programming Cheatsheet

> Battle-tested, copy-paste-ready Data Structures, Algorithms, and Competitive Programming templates in **Python**, **C++20**, and **Java** — verified on every commit.

[![CI](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Languages](https://img.shields.io/badge/Languages-Python%20%7C%20C%2B%2B20%20%7C%20Java-blue.svg)](#table-of-contents)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)

[Data Structures](#data-structures) · [Algorithms & Patterns](#algorithms--patterns) · [Utilities](#utilities) · [Constraint Guide](#constraints-to-complexity-guide) · [Roadmap](./ROADMAP.md) · [Contributing](./CONTRIBUTING.md)

---

## Table of Contents

### Data Structures

| Topic | Key Operations & Use Cases | Templates |
| :--- | :--- | :--- |
| [Arrays](./data-structures/arrays/) | Random access, in-place transforms, subarrays | [Py](./data-structures/arrays/template.py) · [C++](./data-structures/arrays/template.cpp) · [Java](./data-structures/arrays/Template.java) |
| [Strings](./data-structures/strings/) | Frequency maps, palindromes, pattern matching | [Py](./data-structures/strings/template.py) · [C++](./data-structures/strings/template.cpp) · [Java](./data-structures/strings/Template.java) |
| [Linked List](./data-structures/linked-list/) | Fast/slow pointers, in-place reversal, merge | [Py](./data-structures/linked-list/template.py) · [C++](./data-structures/linked-list/template.cpp) · [Java](./data-structures/linked-list/Template.java) |
| [Stack](./data-structures/stack/) | Expression parsing, balanced brackets, backtracking | [Py](./data-structures/stack/template.py) · [C++](./data-structures/stack/template.cpp) · [Java](./data-structures/stack/Template.java) |
| [Queue](./data-structures/queue/) | FIFO buffering, level-order traversal, deque | [Py](./data-structures/queue/template.py) · [C++](./data-structures/queue/template.cpp) · [Java](./data-structures/queue/Template.java) |
| [HashMap](./data-structures/hashmap/) | $O(1)$ average lookup, counting, prefix maps | [Py](./data-structures/hashmap/template.py) · [C++](./data-structures/hashmap/template.cpp) · [Java](./data-structures/hashmap/Template.java) |
| [Binary Tree](./data-structures/binary-tree/) | DFS/BFS traversals, depth, diameter, LCA | [Py](./data-structures/binary-tree/template.py) · [C++](./data-structures/binary-tree/template.cpp) · [Java](./data-structures/binary-tree/Template.java) |
| [Binary Search Tree](./data-structures/bst/) | Ordered search, successor/predecessor, validation | [Py](./data-structures/bst/template.py) · [C++](./data-structures/bst/template.cpp) · [Java](./data-structures/bst/Template.java) |
| [Heap / Priority Queue](./data-structures/heap/) | Top-$K$, streaming median, greedy scheduling | [Py](./data-structures/heap/template.py) · [C++](./data-structures/heap/template.cpp) · [Java](./data-structures/heap/Template.java) |
| [Disjoint Set (DSU)](./data-structures/disjoint-set/) | Dynamic connectivity, Kruskal MST, cycle detection | [Py](./data-structures/disjoint-set/template.py) · [C++](./data-structures/disjoint-set/template.cpp) · [Java](./data-structures/disjoint-set/Template.java) |

### Algorithms & Patterns

| Pattern | Typical Time | Use Cases | Templates |
| :--- | :--- | :--- | :--- |
| [Sliding Window](./algorithms/sliding-window/) | $O(n)$ | Contiguous subarrays / substrings | [Py](./algorithms/sliding-window/template.py) · [C++](./algorithms/sliding-window/template.cpp) · [Java](./algorithms/sliding-window/Template.java) |
| [Two Pointers](./algorithms/two-pointers/) | $O(n)$ | Sorted pairs, partitioning, deduplication | [Py](./algorithms/two-pointers/template.py) · [C++](./algorithms/two-pointers/template.cpp) · [Java](./algorithms/two-pointers/Template.java) |
| [Binary Search](./algorithms/binary-search/) | $O(\log n)$ | Sorted lookup, monotonic search on answer | [Py](./algorithms/binary-search/template.py) · [C++](./algorithms/binary-search/template.cpp) · [Java](./algorithms/binary-search/Template.java) |
| [Prefix Sum](./algorithms/prefix-sum/) | $O(1)$ query | Range sums, 2D submatrix queries, subarray counts | [Py](./algorithms/prefix-sum/template.py) · [C++](./algorithms/prefix-sum/template.cpp) · [Java](./algorithms/prefix-sum/Template.java) |
| [Monotonic Stack](./algorithms/monotonic-stack/) | $O(n)$ | Next greater/smaller, histogram area, span | [Py](./algorithms/monotonic-stack/template.py) · [C++](./algorithms/monotonic-stack/template.cpp) · [Java](./algorithms/monotonic-stack/Template.java) |
| [Monotonic Queue](./algorithms/monotonic-queue/) | $O(n)$ | Sliding window min/max, DP optimization | [Py](./algorithms/monotonic-queue/template.py) · [C++](./algorithms/monotonic-queue/template.cpp) · [Java](./algorithms/monotonic-queue/Template.java) |
| [DFS & BFS](./algorithms/dfs-bfs/) | $O(V + E)$ | Graph/grid traversal, shortest unweighted path | [Py](./algorithms/dfs-bfs/template.py) · [C++](./algorithms/dfs-bfs/template.cpp) · [Java](./algorithms/dfs-bfs/Template.java) |
| [Dynamic Programming](./algorithms/dp/) | $O(n)$–$O(n^2)$ | Optimal substructure, counting, knapsack, strings | [Py](./algorithms/dp/template.py) · [C++](./algorithms/dp/template.cpp) · [Java](./algorithms/dp/Template.java) |
| [Greedy](./algorithms/greedy/) | $O(n \log n)$ | Intervals, scheduling, local-to-global choices | [Py](./algorithms/greedy/template.py) · [C++](./algorithms/greedy/template.cpp) · [Java](./algorithms/greedy/Template.java) |
| [Backtracking](./algorithms/backtracking/) | Exponential | Permutations, subsets, constraint search | [Py](./algorithms/backtracking/template.py) · [C++](./algorithms/backtracking/template.cpp) · [Java](./algorithms/backtracking/Template.java) |
| [Divide & Conquer](./algorithms/divide-and-conquer/) | $O(n \log n)$ | Merge sort, quick sort, max subarray, inversions | [Py](./algorithms/divide-and-conquer/template.py) · [C++](./algorithms/divide-and-conquer/template.cpp) · [Java](./algorithms/divide-and-conquer/Template.java) |

### Utilities

- [Common Utilities Overview](./utils/)
  - [Array Utilities](./utils/array_utils.py)
  - [Bit Manipulation Utilities](./utils/bit_utils.py)
  - [Combinatorics (`nCr`, `nPr`, Catalan)](./utils/combinatorics.py)
  - [Fast Modular Exponentiation & Primes](./utils/fast_mod_exp.py)
  - [GCD, LCM & Extended Euclidean](./utils/gcd_lcm.py)

---

## Constraints-to-Complexity Guide

Use input constraints to immediately narrow down the viable algorithm class in interviews and contests (~$10^8$ operations/sec in C++, ~$10^7$ in PyPy/Java):

| Input Size $N$ | Target Complexity | Typical Patterns |
| :--- | :--- | :--- |
| $N \le 12$ | $O(N!)$ | Backtracking, permutations |
| $N \le 20$ | $O(2^N \cdot N)$ | Bitmask DP, subset enumeration, meet-in-the-middle |
| $N \le 500$ | $O(N^3)$ | Floyd-Warshall, interval DP, matrix multiplication |
| $N \le 5{,}000$ | $O(N^2)$ | 2D DP, quadratic graph/pair checks |
| $N \le 2 \cdot 10^5$ | $O(N \log N)$ or $O(N)$ | Sorting, Binary Search, Heap, DSU, Sliding Window, SegTree/BIT |
| $N \le 10^7$ | $O(N)$ | Linear scan, Sieve, Two Pointers, Prefix Sum |
| $N \ge 10^9$ | $O(\log N)$ or $O(\sqrt{N})$ | Binary Search on Answer, Fast Exponentiation, Matrix Expo, Math |

---

## Quick Start

```bash
git clone https://github.com/Dash10107/dsa-cheatsheet.git
cd dsa-cheatsheet

# Verify all templates compile and pass checks
make check
```

## Contributing & Roadmap

This repository is actively evolving into a complete DSA + Competitive Programming handbook (see [`ROADMAP.md`](./ROADMAP.md)).

- New advanced CP modules ship in **Python** and **C++20**, with **Java ports** tracked as `good first issue` tickets.
- Read [`CONTRIBUTING.md`](./CONTRIBUTING.md) for our template quality contract, Conventional Commits style, and PR checklist.
- Report security issues privately via [`SECURITY.md`](./SECURITY.md).

## License

MIT — see [`LICENSE`](./LICENSE).
