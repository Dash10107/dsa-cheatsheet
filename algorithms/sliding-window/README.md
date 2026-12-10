# Sliding Window Pattern

> **Templates:** [Python (`template.py`)](./template.py) · [C++20 (`template.cpp`)](./template.cpp) · [Java (`Template.java`)](./Template.java)
> **Quick insert:** `dsa get sliding-window --lang py --copy` (`pip install dsa-templates` · `npx dsa-templates`) or type `sw` + `Tab` with the [VS Code extension](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates).

Sliding Window maintains a dynamic contiguous subarray or substring `[left, right]` by expanding `right` and shrinking `left`, turning naive $O(N^2)$ subarray checks into $O(N)$ (or $O(N \log K)$ when combined with a balanced heap/BST).

## When to Use (Recognition Signals)

| Variant | Signal | Time Complexity |
| :--- | :--- | :--- |
| **Fixed-Size Window** | *"Maximum/minimum/average over every subarray of exact length $k$"* | $O(N)$ |
| **Variable-Size Shrinkable Window** | *"Longest/shortest subarray with sum $\le S$, $\ge S$, or at most $K$ distinct"* (requires **monotonicity** as window grows!) | $O(N)$ |
| **`atMost(K) - atMost(K - 1)` Trick** | *"Count subarrays with **exact** $K$ distinct elements / exact $K$ odds"* | $O(N)$ |
| **Monotonic Deque Window** | *"Sliding window maximum/minimum"* | $O(N)$ |
| **Dual-Heap / Balanced Multiset Window** | *"Sliding window median, L1 equalization cost, or MEX"* | $O(N \log K)$ |

## Common Pitfalls & Edge Cases

- **Negative numbers break standard Sliding Window:** If an array has negative numbers, shrinking `left` can *increase* the sum, destroying monotonicity! Switch to [Prefix Sum + HashMap](../prefix-sum/) or [Monotonic Queue](../monotonic-queue/) on prefix sums (e.g., LC 862).
- **Exact $K$ vs At Most $K$:** Never try to directly shrink for *"exactly $K$ distinct"* in one loop without accounting for valid sub-prefixes; use `count_at_most(k) - count_at_most(k - 1)` (or maintain a 3-pointer window).
- **Clean dictionary cleanup:** When decrementing `freq[arr[left]]`, delete the key when it hits `0` so `len(freq)` accurately reflects the number of distinct elements.
- **Lazy-deletion dual heaps:** Always prune stale heap tops **before** deciding which heap a newly removed element belongs to (especially critical when `k == 1` or duplicates exist).

## Curated Problem Ladder

### Easy
- [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/)

### Medium
- [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
- [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
- [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)
- [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/)
- [1438. Longest Continuous Subarray With Abs Diff ≤ Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)

### Hard & Competitive Programming
- [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
- [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)
- [480. Sliding Window Median](https://leetcode.com/problems/sliding-window-median/)
- [992. Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/)
- [CSES — Sliding Window Median](https://cses.fi/problemset/task/1076) & [Sliding Window Cost](https://cses.fi/problemset/task/1077)
