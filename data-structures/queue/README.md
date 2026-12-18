# Queue

### 📖 When to Use
For FIFO operations, BFS, and level-order processing.

### ⏱ Complexity
- Time: O(1) enqueue/dequeue
- Space: O(N)

---

## 🔥 LeetCode Problems

### Easy
- [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/)
- [Moving Average from Data Stream](https://leetcode.com/problems/moving-average-from-data-stream/)

### Medium
- [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)
- [Design Hit Counter](https://leetcode.com/problems/design-hit-counter/)
- [Perfect Squares BFS](https://leetcode.com/problems/perfect-squares/)
- [Task Scheduler](https://leetcode.com/problems/task-scheduler/)
- [Reorganize String](https://leetcode.com/problems/reorganize-string/)

### Hard
- [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/)
- [LFU Cache](https://leetcode.com/problems/lfu-cache/)

💬 **Discussion**: [LeetCode Queue Guide](https://leetcode.com/discuss/general-discussion/657507/)

---

## ⚠️ Common Pitfalls

- **Using a list / vector as a queue:** Removing from the front of a Python `list` (`pop(0)`) or a C++ `vector` is O(N) per dequeue — use `collections.deque`, `std::queue`/`std::deque`, or Java's `ArrayDeque` for O(1) ends.
- **Dequeuing from an empty queue:** Check emptiness before `popleft()`/`poll()`/`front()`; in C++ calling `front()` on an empty queue is undefined behavior.
- **Forgetting to mark visited on enqueue (BFS):** Mark nodes when they enter the queue, not when they leave it, or the same node can be enqueued many times and blow up the traversal.
- **Mixing levels in level-order traversal:** Snapshot the queue size at the start of each level (`for _ in range(len(q))`) so children enqueued during the level are not processed as part of it.
- **Circular queue full vs. empty:** With head/tail indices, `head == tail` is ambiguous — keep a size counter or leave one slot unused, and advance indices modulo capacity.
- **Using a priority queue when FIFO is required:** A heap returns by priority, not arrival order; reach for it only when ordering by key is actually intended.
