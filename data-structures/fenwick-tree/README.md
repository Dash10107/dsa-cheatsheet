# Fenwick Tree (Binary Indexed Tree / BIT)

A Fenwick Tree maintains prefix sums (or XORs) over an array in $O(\log N)$ per update and query with roughly **2–3× smaller constant factor** and **4× less memory** than a Segment Tree.

## Visual Diagram (`i & -i` Responsibility Ranges)

```text
1-based internal BIT: tree[i] covers length (i & -i), interval (i - lsb, i]

0-based arr    : |a[0] |a[1] |a[2] |a[3] |a[4] |a[5] |a[6] |a[7] |
Index (1-based): |  1  |  2  |  3  |  4  |  5  |  6  |  7  |  8  |
Binary         : |0001 |0010 |0011 |0100 |0101 |0110 |0111 |1000 |
lsb = i & -i   : |  1  |  2  |  1  |  4  |  1  |  2  |  1  |  8  |
-----------------+-----+-----+-----+-----+-----+-----+-----+-----+
tree[8] [1..8] : [===============================================]
tree[4] [1..4] : [=======================]
tree[2] [1..2] : [===========]
tree[6] [5..6] :                         [===========]
tree[1] [1..1] : [=====]
tree[3] [3..3] :             [=====]
tree[5] [5..5] :                         [=====]
tree[7] [7..7] :                                     [=====]

Point update  add(idx=2, delta)  -> i = idx + 1 = 3, walk UP via i += i & -i:
  3 (0011) -> 4 (0100) -> 8 (1000) -> stop (> n)
  Updates: tree[3], tree[4], tree[8]

Prefix query  prefix_sum(idx=6)  -> i = idx + 1 = 7, walk DOWN via i -= i & -i:
  7 (0111) -> 6 (0110) -> 4 (0100) -> 0 (stop)
  Sums: tree[7] ([7..7]) + tree[6] ([5..6]) + tree[4] ([1..4]) = [1..7] (a[0..6])
```

## When to Use (Recognition Signals)

- **Point update + Range sum / XOR query** ($N, Q \le 5 \cdot 10^5$)
- **Range add + Range sum** without writing a full Lazy Segment Tree → use **Dual-BIT (`RangeFenwick`)**
- **Inversion counting / "count smaller elements to the right"** (coordinate compression + BIT)
- **Order-statistic multiset ($k$-th smallest element)** over compressed values $[0, M-1]$ → use $O(\log M)$ **Fenwick binary lifting** (`lower_bound`)
- **Subtree / Path queries on Trees** → pair with Euler Tour (`tin[u]`, `tout[u]`) + XOR/Sum BIT

## Complexity Cheat Table

| Variant & Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Build from array (`from_array`) | $O(N)$ | $O(N)$ |
| Point add / Prefix sum / Range sum | $O(\log N)$ | $O(N)$ |
| `lower_bound(target)` ($k$-th order statistic) | $O(\log N)$ | $O(1)$ auxiliary |
| `RangeFenwick` (`range_add` + `range_sum`) | $O(\log N)$ | $O(N)$ (two arrays) |
| `XorFenwick` (`range_xor_update` + `point_query`) | $O(\log N)$ | $O(N)$ |

## Common Pitfalls & Edge Cases

- **0-indexed externally, 1-indexed internally:** BIT's `i += i & -i` loops forever if `i == 0`! All classes here expose a **clean 0-based inclusive API** `[left, right]` and shift `+1` internally so you never hit off-by-one bugs during a contest.
- **Invertible operations only:** BIT works for `+` and `^`, **not** arbitrary `min`/`max` over ranges `[l, r]` (use Sparse Table or Segment Tree for range min/max).
- **`lower_bound` requires non-negative frequencies:** Only use binary lifting on a frequency BIT where every stored value is $\ge 0$.
- **64-bit sums in C++:** Always store `long long` in `tree` to prevent 32-bit overflow during range sums.

## Templates

- **Python:** [`template.py`](./template.py) (`FenwickTree`, `RangeFenwick`, `XorFenwick`)
- **C++20:** [`template.cpp`](./template.cpp) (`FenwickTree`, `RangeFenwick`, `XorFenwick`)
- **Java:** [`Template.java`](./Template.java) (`Fenwick`, `RangeFenwick`, `XorFenwick`)

## Curated Problem Ladder

### Core Practice
- [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) (Medium)
- [315. Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) (Hard — coordinate compression + BIT)
- [CSES — Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648)
- [CSES — Range Update Queries](https://cses.fi/problemset/task/1651)

### Hard & Competitive Programming
- [1649. Create Sorted Array through Instructions](https://leetcode.com/problems/create-sorted-array-through-instructions/) (Hard)
- [2916. Subarrays Distinct Element Sum of Squares II](https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-ii/) (Hard — Dual-BIT `RangeFenwick`)
- [3841. Palindromic Path Queries in a Tree](https://leetcode.com/problems/palindromic-path-queries-in-a-tree/) (Hard — Euler Tour + `XorFenwick` + LCA)
- [CSES — Subtree Queries](https://cses.fi/problemset/task/1137)
- [Codeforces 1354D — Multiset](https://codeforces.com/problemset/problem/1354/D) (1900 — BIT $k$-th element binary lifting)
