# Arrays Data Structure

> **Templates:** [Python (`template.py`)](./template.py) · [Python Full Impl (`implementation.py`)](./implementation.py) · [C++20 (`template.cpp`)](./template.cpp) · [Java (`Template.java`)](./Template.java)
> **Fast setup:** Install [**DSA Templates** for VS Code](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) (`ext install dash10107.dsa-templates`) or the CLI (`pip install dsa-templates` · `npx dsa-templates setup`).

Arrays store elements in contiguous memory, giving $O(1)$ random access and superior CPU cache locality. Almost every linear-time interview and competitive programming pattern builds directly on top of arrays.

## When to Use & Pattern Triggers

| Problem Signal | Technique | Target Complexity |
| :--- | :--- | :--- |
| Static range sums / subarray sum equals $K$ (with negatives) | [Prefix Sum](../../algorithms/prefix-sum/) + HashMap | $O(N)$ |
| Contiguous subarray with monotonic condition (positives / distinct count) | [Sliding Window](../../algorithms/sliding-window/) | $O(N)$ |
| Sorted pair/triplet search, partitioning, in-place dedup | [Two Pointers](../../algorithms/two-pointers/) | $O(N)$ |
| Range add updates followed by final array reconstruction | Difference Array (`diff[l] += v; diff[r + 1] -= v`) | $O(1)$ update, $O(N)$ build |
| Maximum subarray sum | Kadane's Algorithm | $O(N)$ time, $O(1)$ space |
| Values in `[1..N]` requiring $O(1)$ extra space | Cyclic Sort / Index-Sign Marking | $O(N)$ time, $O(1)$ space |

## Complexity Cheat Table

| Operation | Static Array | Dynamic Array (`list` / `std::vector` / `ArrayList`) |
| :--- | :--- | :--- |
| Index Access (`arr[i]`) | $O(1)$ | $O(1)$ |
| Append at End | — | $O(1)$ amortized |
| Insert / Delete at Index $i$ | $O(N)$ | $O(N)$ |
| Linear Search | $O(N)$ | $O(N)$ |
| Binary Search (sorted) | $O(\log N)$ | $O(\log N)$ |

## Common Pitfalls & Edge Cases

- **Empty or single-element arrays:** Always guard `n == 0` before indexing `arr[0]` or taking `k % n` (e.g., array rotation).
- **32-bit integer overflow in C++/Java:** Prefix sums or products over $N = 10^5$ elements with $|a_i| \le 10^9$ exceed `int` (`2.1e9`) — always accumulate in `long long` / `long`.
- **Hidden $O(N^2)$ copies in Python:** Slicing `arr[l:r]` or doing `arr.pop(0)` / `arr.insert(0, x)` inside a loop is $O(N)$ per step! Pass index bounds `(l, r)` or use `collections.deque`.
- **Difference array off-by-one:** Allocate `diff` of size `n + 1` so `diff[r + 1] -= val` is safe when `r == n - 1`.

## Curated Problem Ladder

### Easy
- [1. Two Sum](https://leetcode.com/problems/two-sum/)
- [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)
- [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)

### Medium
- [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) (Kadane's)
- [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)
- [189. Rotate Array](https://leetcode.com/problems/rotate-array/) (3-reversal in-place)
- [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

### Hard & Competitive Programming
- [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) (Cyclic sort in $O(1)$ space)
- [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- [CSES — Maximum Subarray Sum](https://cses.fi/problemset/task/1643)
- [CSES — Subarray Sums II](https://cses.fi/problemset/task/1661)
