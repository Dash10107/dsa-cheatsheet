# Square-Root Decomposition, Step-Size Bucketing & Mo's Algorithm

$O(\sqrt{N})$ techniques solve range queries, arithmetic-progression updates, and offline frequency queries that Segment Trees either cannot express easily or require far more code to implement.

## When to Use (Recognition Signals)

| Problem Clue | Technique | Time Complexity |
| :--- | :--- | :--- |
| Range updates/queries on non-trivial block statistics (e.g., sorted blocks, custom thresholds) | **Block Decomposition** (block size $B \approx \sqrt{N}$) | $O(\sqrt{N})$ per op |
| Queries with step size $k$ (`for i in range(l, r + 1, k)`) or sum of sizes $\le N$ | **Step-Size (Heavy/Light) Bucketing** ($k < \sqrt{N}$ batched strided diff array vs $k \ge \sqrt{N}$ direct loop) | $O((N + Q)\sqrt{N})$ |
| **Offline** range queries (`[l, r]`, no updates) where adding/removing 1 element is $O(1)$ (distinct count, mode frequency, $\sum c_x^2 \cdot x$) | **Mo's Algorithm** (serpentine odd/even block sort) | $O((N + Q)\sqrt{N})$ |

## Common Pitfalls & Edge Cases

- **Serpentine (zigzag) ordering in Mo's Algorithm:** Sorting by `(l // B, r if (l // B) % 2 == 0 else -r)` cuts right-pointer movement roughly in **half** compared to plain `(l // B, r)`.
- **Mo's pointer order (`expand` before `shrink`):** Always expand `[cur_l, cur_r]` *before* shrinking it (`while cur_l > l`, `while cur_r < r`, then `while cur_l < l`, `while cur_r > r`). Otherwise a temporary empty/inverted interval can underflow frequency counts!
- **Strided difference-array end index:** For indices $l, l + k, l + 2k, \dots \le r$, the first index *past* the last updated element is `last = l + ((r - l) // k + 1) * k`. Always allocate `diff` of size `n + B + 1` so `diff[last]` never goes out of bounds.
- **Multiplicative difference array requires `gcd(v, mod) == 1`:** Under a prime modulus (like $10^9 + 7$), invert `v` with `pow(v, mod - 2, mod)` (handle `v % mod == 0` separately if zero multipliers are allowed).

## Templates

- **Python:** [`template.py`](./template.py) (`SqrtBlockArray`, `apply_strided_range_mul`, `mo_distinct_count`)
- **C++20:** [`template.cpp`](./template.cpp) (full C++20 parity)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Core & Hard Practice
- [3655. XOR After Range Multiplication Queries II](https://leetcode.com/problems/xor-after-range-multiplication-queries-ii/) (Hard — Step-Size Bucketing + Multiplicative Strided Difference Array)
- [SPOJ — DQUERY](https://www.spoj.com/problems/DQUERY/) (Classic Mo's Algorithm — Distinct Elements in Range)
- [Codeforces 86D — Powerful Array](https://codeforces.com/problemset/problem/86/D) (2200 — Mo's Algorithm)
- [Codeforces 617E — XOR and Favorite Number](https://codeforces.com/problemset/problem/617/E) (2200 — Mo's Algorithm + Prefix XOR)
- [Codeforces 103D — Time to Raid Cowavans](https://codeforces.com/problemset/problem/103/D) (2100 — Step-Size Bucketing)
- [Codeforces 1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) (2100 — Heavy/Light Modulo Bucketing)
