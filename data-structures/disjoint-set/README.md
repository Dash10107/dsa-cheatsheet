# Disjoint Set (Union-Find)

## Visual Diagram (Union by Size & Path Compression)

```text
Union by size: hang the smaller tree under the root of the larger one.

  union(3, 6):  find(3) = 1 (size 4),  find(6) = 5 (size 2)

        1                5                      1
      / | \              |       ->           / | \ \
     2  3  4             6                   2  3  4  5
                                                      |
                                                      6

  parent[5] = 1,  size[1] = 4 + 2 = 6

Path compression: find(4) points every node on its path straight at the root.

  before find(4)              after find(4)
    0                           0
    |                         / | \
    1                        1  2  4
    |
    2
    |
    4

  parent[4] = parent[2] = 0, so the next find(4) takes one step.
```

### 📖 When to Use
For connectivity problems and dynamic graph operations.

### ⏱ Complexity
- Time: O(α(N)) where α is inverse Ackermann function
- Space: O(N)

## Common Pitfalls & Edge Cases

- **Compare roots, not parents:** `parent[u] == parent[v]` is only true when both point at the same node right now, which misses nodes deeper in the tree. Always compare `find(u) == find(v)` (that is what `connected` does).
- **`u == v` before counting a merge:** a self-loop or a repeated edge must not reduce the component count. Check that the roots differ before decrementing; `union` returns `False` in that case and leaves `components` unchanged.
- **0-based vs 1-based node IDs:** the templates index nodes `0..n-1`. For a 1-based input either build `UnionFind(n + 1)` and ignore index 0 (remember it then counts as one extra component), or subtract 1 from every ID.
- **No path compression in `RollbackDSU`:** `rollback()` only restores what `union` changed. Path compression rewrites `parent` inside `find`, so it would leave links that a rollback cannot undo. Keep `RollbackDSU` on union by size alone (O(log N) per operation).

---

## 🔥 LeetCode Problems

### Easy
- [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)
- [Friend Circles / Number of Provinces](https://leetcode.com/problems/number-of-provinces/)

### Medium
- [Redundant Connection](https://leetcode.com/problems/redundant-connection/)
- [Accounts Merge](https://leetcode.com/problems/accounts-merge/)
- [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/)
- [Evaluate Division](https://leetcode.com/problems/evaluate-division/)
- [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/)

### Hard
- [Redundant Connection II](https://leetcode.com/problems/redundant-connection-ii/)
- [Similar RGB Color](https://leetcode.com/problems/similar-rgb-color/)

💬 **Discussion**: [LeetCode Union-Find Guide](https://leetcode.com/discuss/general-discussion/657507/)
