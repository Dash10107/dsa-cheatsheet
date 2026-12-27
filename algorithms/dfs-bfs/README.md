# DFS / BFS

## Breadth-First Search (BFS)

BFS is an algorithm for traversing or searching tree or graph data structures. It starts at a selected node (the "source") and explores all of the neighbor nodes at the present depth prior to moving on to the nodes at the next depth level.

### 🤔 How it works
*   It uses a **queue** (First-In, First-Out) data structure.
*   Start by adding the source node to the queue and marking it as visited.
*   While the queue is not empty, remove the first node from the queue.
*   Visit all of its unvisited neighbors, mark them as visited, and add them to the queue.
*   This process continues until the queue is empty, ensuring that nodes are explored level by level.

### ✨ Key Characteristics
*   **Finds the shortest path** in an unweighted graph.
*   It is a **complete** algorithm, meaning if a solution exists, BFS is guaranteed to find it.
*   Can be more memory-intensive, especially for wide graphs.

### 📖 Applications
*   **Shortest Path Finding:** Used in GPS navigation to find the shortest route.
*   **Web Crawlers:** Search engine crawlers use BFS to discover and index web pages.
*   **Social Networks:** Finding all friends of a person at a specific distance or level.

---

## Depth-First Search (DFS)

DFS is an algorithm for traversing or searching tree or graph data structures. The algorithm starts at the root node and explores as far as possible along each branch before backtracking.

### 🤔 How it works
*   It uses a **stack** (Last-In, First-Out) data structure, which can be implemented with recursion.
*   Start from a source node, mark it as visited, and push it onto the stack.
*   Take the top item from the stack and explore one of its unvisited neighbors.
*   Mark the neighbor as visited and push it onto the stack.
*   This process continues until it reaches a "dead end" (a node with no unvisited neighbors).
*   It then backtracks by popping from the stack to the previous node and explores another unvisited branch.

### ✨ Key Characteristics
*   **Less memory-intensive** than BFS.
*   May not find the shortest path.
*   Can get stuck in infinite loops in graphs with cycles if not implemented carefully (by keeping track of visited nodes).

### 📖 Applications
*   **Cycle Detection:** Detecting cycles in a graph.
*   **Solving Puzzles:** Such as mazes and Sudoku puzzles.
*   **Topological Sorting:** Used for scheduling tasks with dependencies.

---

## ⏱ Complexity Table

| Representation / Traversal | Time Complexity | Space Complexity (auxiliary) |
| :--- | :--- | :--- |
| Adjacency list — DFS or BFS ($V$ vertices, $E$ edges) | $O(V + E)$ | $O(V)$ visited + $O(V)$ stack/queue; graph stored in $O(V + E)$ |
| Adjacency matrix — DFS or BFS ($V \times V$) | $O(V^2)$ | $O(V)$ visited + $O(V)$ stack/queue; matrix stored in $O(V^2)$ |
| Grid — DFS or BFS ($R \times C$, 4-directional) | $O(R \cdot C)$ | $O(R \cdot C)$ visited + $O(R \cdot C)$ stack/queue worst case |
| Recursive DFS call stack | $O(V + E)$ on a list / $O(V^2)$ on a matrix | $O(V)$ worst case on a path graph; $O(h)$ on a tree |
| Iterative BFS queue | Same as the representation above | $O(V)$ worst case (widest level); $O(w)$ on a tree |

Both traversals visit every vertex reachable from the source and examine each adjacency list once. In an undirected graph, each edge may be examined from both endpoints; a traversal from one source does not visit other components of a disconnected graph. Prefer DFS when memory is tight on deep trees ($O(h)$ recursion stack) and BFS when the shortest unweighted path is required (queue holds up to one level, $O(w)$).

---

## Common Pitfalls & Edge Cases

- **Queueing a cell twice in BFS.** Start at the top left of a 2 × 2 grid. Both the right and bottom neighbors can reach the bottom right before it leaves the queue. Mark each cell visited when you enqueue it, including the start, so only the first neighbor adds it.
- **Missing disconnected components.** In an undirected graph with edges `(0, 1)` and `(2, 3)`, a search from `0` misses `2` and `3`. To count components, loop over all vertices and start a search at each unvisited one. Keep the same visited set across searches so each component counts once, including isolated vertices.
- **Mixing vertex labels and array indices.** For labels `1..n`, index `n` falls outside an array of length `n`. Either subtract one from every label (including the source) or allocate `n + 1` entries for both the adjacency list and the visited array and skip index `0`.
- **Overflowing Python's recursion limit.** A path of 200,000 vertices can trigger `RecursionError` in recursive DFS even though each vertex has at most two neighbors. Use an explicit stack with `append()` and `pop()` for deep graphs.

---

## 🔥 LeetCode Problems

### BFS
- [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (Medium)
- [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (Medium)
- [01 Matrix](https://leetcode.com/problems/01-matrix/) (Medium)
- [Word Ladder](https://leetcode.com/problems/word-ladder/) (Hard)

### DFS
- [Number of Islands](https://leetcode.com/problems/number-of-islands/) (Medium)
- [Flood Fill](https://leetcode.com/problems/flood-fill/) (Easy)
- [Clone Graph](https://leetcode.com/problems/clone-graph/) (Medium)
- [Course Schedule](https://leetcode.com/problems/course-schedule/) (Medium)
- [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) (Medium)
- [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) (Hard)
- [Word Ladder II](https://leetcode.com/problems/word-ladder-ii/) (Hard)


💬 **Discussion**: [LeetCode DFS/BFS Guide](https://leetcode.com/discuss/general-discussion/657507/)