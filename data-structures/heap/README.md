# Heap / Priority Queue Data Structure

> **Templates:** [Python (`template.py`)](./template.py) · [C++20 (`template.cpp`)](./template.cpp) · [Java (`Template.java`)](./Template.java)
> **Quick insert:** `dsa get heap --lang py --copy` (`pip install dsa-templates` · `npx dsa-templates`) or type `heap` + `Tab` with the [VS Code extension](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates).

A Binary Heap is a complete binary tree maintaining the min-heap or max-heap invariant, providing $O(1)$ access to the extremum and $O(\log N)$ insertion and extraction.

## Visual Diagram (Array Index Mapping & Sift-Up)

```text
A min-heap stored in an array: children of i are 2i+1 and 2i+2, parent is (i-1)//2.

  index:  0  1  2  3  4  5  6
  value: [1, 3, 2, 7, 4, 5, 6]

                 1 (0)
              /        \
          3 (1)          2 (2)
          /   \          /   \
      7 (3)   4 (4)  5 (5)   6 (6)

  children of index 1: 2*1+1 = 3 and 2*1+2 = 4  ->  7 and 4
  parent of index 5:   (5-1)//2 = 2              ->  2

push(0): append at index 7, then swap with the parent while it is smaller.

  [1, 3, 2, 7, 4, 5, 6, 0]   0 < parent 7 (index 3): swap
  [1, 3, 2, 0, 4, 5, 6, 7]   0 < parent 3 (index 1): swap
  [1, 0, 2, 3, 4, 5, 6, 7]   0 < parent 1 (index 0): swap
  [0, 1, 2, 3, 4, 5, 6, 7]   at the root: stop after log2(8) = 3 swaps
```

## When to Use (Recognition Signals)

| Problem Signal | Pattern | Time Complexity |
| :--- | :--- | :--- |
| *"Top $K$ largest / smallest / most frequent"* | Size-$K$ Min-Heap (for top-$K$ largest) or `heapify` | $O(N \log K)$ |
| *"Merge $K$ sorted lists / arrays / matrix rows"* | Min-Heap of `(val, list_id, idx)` | $O(N \log K)$ |
| *"Running median of a stream / sliding window"* | **Two Heaps** (max-heap for lower half + min-heap for upper half) | $O(\log N)$ per insert |
| *"Greedy scheduling / regret greedy"* (deadlines, refueling, courses, IPO) | Push candidates into heap, pop worst choice when budget overflows | $O(N \log N)$ |
| *"Shortest path with non-negative weights"* | Dijkstra's Algorithm with stale-entry skip | $O((V + E) \log V)$ |

## Complexity Cheat Table

| Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Build from array (`heapq.heapify` / `make_heap`) | **$O(N)$** (Floyd's bottom-up sift-down) | $O(1)$ in-place |
| Peek min / max (`heap[0]` / `pq.top()`) | $O(1)$ | $O(1)$ |
| Push / Pop | $O(\log N)$ | $O(1)$ |
| Lazy deletion (with tombstone `delayed` counter) | $O(\log N)$ amortized | $O(N)$ |

## Common Pitfalls & Edge Cases

- **Python `heapq` is a MIN-heap only:** Negate numeric values (`-x`) for a max-heap—and remember to negate back on pop!
- **Tuple tie-breaking crash in Python:** Pushing `(priority, node)` into `heapq` raises `TypeError` when two priorities tie and `node` is not comparable (e.g., `ListNode` or `dict`). Include a unique monotonic tie-breaker: `(priority, counter, node)`.
- **C++ `priority_queue` is a MAX-heap by default:** Use `priority_queue<T, vector<T>, greater<T>>` for a min-heap (and note the comparator in `priority_queue` is inverted relative to `std::sort`!).
- **Top-$K$ largest uses a MIN-heap of size $K$:** Pop the smallest element whenever `len(heap) > k` so the $K$ largest survive.

## Curated Problem Ladder

### Easy / Medium
- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) (Medium)
- [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (Medium)
- [373. Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) (Medium)
- [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) (Medium)
- [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (Medium)

### Hard & Competitive Programming
- [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) (Hard)
- [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (Hard — Dual Heaps)
- [502. IPO](https://leetcode.com/problems/ipo/) (Hard — Two-Stage Greedy Heap)
- [630. Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) (Hard — Regret Greedy Max-Heap)
- [871. Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) (Hard — Regret Greedy)
- [Codeforces 1526C2 — Potions (Hard Version)](https://codeforces.com/problemset/problem/1526/C2) (1600 — Classic Regret Greedy)
