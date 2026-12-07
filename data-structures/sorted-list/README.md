# SortedList (Order-Statistic Multiset)

A self-contained, zero-dependency Python **`SortedList`** (sqrt-bucketed list with maintained block-max index) built specifically for **Codeforces / CSES / AtCoder**, where `sortedcontainers` is not installed, paired with a C++20 GNU PBDS `ordered_set` / order-statistic wrapper.

## When to Use (Recognition Signals)

- **Python on Codeforces / CSES** where you wish you had C++ `std::multiset` or `ordered_set` (`find_by_order` / `order_of_key`)!
- *"Insert, delete, count `< x`, find $k$-th smallest element dynamically"* ($N \le 2 \cdot 10^5$)
- Sliding window median, sliding window order statistics, coordinate-free rank queries, greedy *"pick smallest element $\ge x$"* (`bisect_left`).

## Complexity Cheat Table

| Operation | Python `SortedList` (Sqrt Buckets) | C++20 PBDS `ordered_set` |
| :--- | :--- | :--- |
| `add(x)` / `discard(x)` | $O(\sqrt{N})$ worst, ~microseconds in PyPy3 | $O(\log N)$ |
| `bisect_left(x)` / `bisect_right(x)` | $O(\sqrt{N})$ | $O(\log N)$ (`order_of_key`) |
| `sl[k]` / `pop(k)` ($k$-th smallest) | $O(\sqrt{N})$ | $O(\log N)$ (`find_by_order`) |
| `x in sl` / `count(x)` | $O(\sqrt{N})$ | $O(\log N)$ |

## Common Pitfalls & Edge Cases

- **Never rebuild `[b[-1] for b in blocks]` on every `add()`:** Maintain a parallel `_maxes` array so locating the target bucket is a single C-speed `bisect_left(self._maxes, val)`.
- **C++ PBDS duplicates:** `tree<T, null_type, less<T>, ...>` stores **unique** keys. For a **multiset**, store `pair<T, int>` with a monotonic unique ID (`{val, timer++}`), and query `order_of_key({val, -1})` for `lower_bound`!

## Templates

- **Python:** [`template.py`](./template.py) (zero-dependency `SortedList`)
- **C++20:** [`template.cpp`](./template.cpp) (`OrderedMultiset` using GNU PBDS on GCC with portable fallback)

## Curated Problem Ladder

- [CSES — Sliding Window Median](https://cses.fi/problemset/task/1076)
- [CSES — Josephus Problem II](https://cses.fi/problemset/task/2163) ($k$-th element + pop)
- [CSES — Salary Queries](https://cses.fi/problemset/task/1144) (Count elements in $[a, b]$)
- [480. Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) (Hard)
- [1649. Create Sorted Array through Instructions](https://leetcode.com/problems/create-sorted-array-through-instructions/) (Hard)
- [2213. Longest Substring of One Repeating Character](https://leetcode.com/problems/longest-substring-of-one-repeating-character/) (Hard)
