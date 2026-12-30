# Sparse Table ($O(1)$ Static Range Queries)

A Sparse Table precomputes answers over all power-of-two intervals $[i, i + 2^k - 1]$ in $O(N \log N)$ time, enabling **$O(1)$** range queries on immutable arrays for any **idempotent** associative operation (`min`, `max`, `gcd`, `lcm`, bitwise `&`, bitwise `|`).

## Visual Diagram (Overlapping Power-of-Two Intervals)

```text
st[k][i] = min over [i, i + 2^k - 1]        arr = [5, 2, 4, 7, 1, 3, 6, 8]

i         :   0   1   2   3   4   5   6   7
k=0 len 1 :   5   2   4   7   1   3   6   8
k=1 len 2 :   2   2   4   1   1   3   6
k=2 len 4 :   2   1   1   1   1
k=3 len 8 :   1

Query min(l = 1, r = 6):  len = 6,  k = floor(log2(6)) = 2,  2^k = 4

i         :   0   1   2   3   4   5   6   7
[l, l+3]  :       |===========|
[r-3, r]  :               |===========|

  min(st[2][1], st[2][3]) = min(1, 1) = 1
  i = 3..4 is counted twice: fine for min/max/gcd, wrong for sum/xor.
```

## When to Use (Recognition Signals)

- **Static (immutable) array** — no point or range updates after build.
- **High query volume** ($Q \le 10^6$) where $O(\log N)$ per query (Segment Tree) is too slow or unnecessarily verbose.
- **Idempotent operation** ($f(x, x) = x$): Range Minimum Query (RMQ), Range Maximum Query, Range GCD/LCM, Range Bitwise AND/OR.
- **Binary Search + RMQ/GCD:** e.g., *"count subarrays whose GCD equals $k$"* or *"longest subarray with `max - min <= limit`"* ($O(N \log N)$).
- **Euler Tour + RMQ = $O(1)$ LCA** on static trees.

## Complexity Cheat Table

| Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Build | $O(N \log N)$ | $O(N \log N)$ |
| Idempotent query (`min`, `max`, `gcd`, `&`, `\|`) | **$O(1)$** | $O(1)$ |
| Non-idempotent associative query (e.g., `sum`, `xor`) | $O(\log N)$ | $O(1)$ |

## Common Pitfalls & Edge Cases

- **Never use $O(1)$ overlapping query for non-idempotent ops** (`sum`, `xor`, `product`) — the two blocks $[l, l + 2^k - 1]$ and $[r - 2^k + 1, r]$ overlap! Use `query_associative(l, r)` (or Prefix Sum / Fenwick Tree) instead.
- **Memory layout matters:** Always allocate `st[k][i]` (outer dimension `LOG ≈ 20`, inner dimension `N`), never `st[i][k]`. This is cache-friendly in C++ and 3–5× faster in Python/PyPy.
- **Single-element & empty-range guards:** Ensure `0 <= l <= r < n`; for `l == r`, `k = (r - l + 1).bit_length() - 1 == 0`, which cleanly returns `st[0][l]`.

## Templates

- **Python:** [`template.py`](./template.py) (`SparseTable` with $O(1)$ `query` and $O(\log N)$ `query_associative`)
- **C++20:** [`template.cpp`](./template.cpp) (`SparseTable<T, Op>` using `std::bit_width`)
- **Java:** [`Template.java`](./Template.java) (`SparseTable` with O(1) min, max, and gcd queries)

## Curated Problem Ladder

### Core Practice
- [CSES — Static Range Minimum Queries](https://cses.fi/problemset/task/1647)
- [SPOJ — RMQSQ (Range Minimum Query)](https://www.spoj.com/problems/RMQSQ/)
- [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) (Medium)

### Hard & Competitive Programming
- [1521. Find a Value of a Mysterious Function Closest to Target](https://leetcode.com/problems/find-a-value-of-a-mysterious-function-closest-to-target/) (Hard — Range Bitwise AND + BS)
- [Codeforces 475D — CGCDSSQ](https://codeforces.com/problemset/problem/475/D) (2000 — Range GCD + Binary Search)
- [Codeforces 514D — R2D2 and Droid Army](https://codeforces.com/problemset/problem/514/D) (2000 — Multi-dim RMQ + Two Pointers)
- [Codeforces 689D — Friends and Subsequences](https://codeforces.com/problemset/problem/689/D) (2100 — Range Max vs Range Min + BS)
