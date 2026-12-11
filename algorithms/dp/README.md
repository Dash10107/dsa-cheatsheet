# Dynamic Programming (DP)

Dynamic programming (DP) is an algorithmic paradigm for solving complex problems by breaking them down into a collection of simpler, overlapping subproblems. The core idea is to solve each subproblem only once and store its result, avoiding redundant computations.

### ⭐ Key Characteristics

1.  **Optimal Substructure:** A problem has optimal substructure if the optimal solution to the overall problem can be constructed from the optimal solutions of its subproblems.
2.  **Overlapping Subproblems:** This property means that a recursive algorithm for the problem solves the same subproblems multiple times. DP stores the solutions to these subproblems to be reused.

---

### 🚀 Approaches

1.  **Memoization (Top-Down):** This is a recursive approach. You write a standard recursive function, but before computing a result, you check if the solution for the specific subproblem has already been calculated and stored in a lookup table.
2.  **Tabulation (Bottom-Up):** This is an iterative approach. It solves the problem by starting from the smallest possible subproblems and building up to the final solution. The results are stored in a table (typically an array).

---

## ⏱ Complexity Table

| DP Pattern | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| 1D DP (linear recurrence, constant-time transition) | $O(N)$ | $O(N)$, reducible to $O(1)$ with rolling variables *provided a fixed-size lookback window* |
| 2D LCS / Edit Distance ($M \times N$) | $O(M \cdot N)$ | $O(M \cdot N)$, reducible to $O(\min(M, N))$ with two rows *returns only the length; subsequence reconstruction requires additional methods* |
| 0/1 Knapsack — 2D table ($N$ items, capacity $W$) | $O(N \cdot W)$ | $O(N \cdot W)$ |
| 0/1 Knapsack — 1D space-optimized | $O(N \cdot W)$ | $O(W)$ (iterate capacity **descending**) |
| LIS — classic DP | $O(N^2)$ | $O(N)$ |
| LIS — patience sorting (`tails` + binary search) | $O(N \log N)$ | $O(N)$ |
| Bitmask DP (TSP / assignment over $N$ items) | $O(2^N \cdot N^2)$ | $O(2^N \cdot N)$ |

Rule of thumb: only the current row (or a bounded window) is needed for most 2D recurrences, so an $O(N^2)$ table can often be shrunk to $O(N)$ space without changing the time bound.

---

### 📖 Common Applications
*   Shortest path algorithms in a graph (e.g., Bellman-Ford, Floyd-Warshall).
*   The Knapsack problem.
*   Sequence alignment in bioinformatics.
*   Matrix chain multiplication.
*   Coin change problems.

---

## 🔥 LeetCode Problems

### Easy
- [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
- [House Robber](https://leetcode.com/problems/house-robber/)
- [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- [Counting Bits](https://leetcode.com/problems/counting-bits/)

### Medium
- [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
- [Coin Change](https://leetcode.com/problems/coin-change/)
- [Word Break](https://leetcode.com/problems/word-break/)
- [Unique Paths](https://leetcode.com/problems/unique-paths/)
- [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)
- [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)

### Hard
- [Word Break II](https://leetcode.com/problems/word-break-ii/)
- [Edit Distance](https://leetcode.com/problems/edit-distance/)

💬 **Discussion**: [LeetCode Dynamic Programming Guide](https://leetcode.com/discuss/post/662866/DP-for-Beginners-Problems-or-Patterns-or-Sample-Solutions/)