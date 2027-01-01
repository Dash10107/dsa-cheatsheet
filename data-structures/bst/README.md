# Binary Search Tree (BST)

## Visual Diagram (Insert & Delete)

```text
Insert 5: go left when smaller, right when larger, and attach at the empty spot.

          8                          8
        /   \                      /   \
       3     10                   3     10
      / \      \       ->        / \      \
     1   6      14              1   6      14
        / \                        / \
       4   7                      4   7
                                   \
                                    5

  5 < 8: left,  5 > 3: right,  5 < 6: left,  5 > 4: right child of 4

Delete 3 (two children): copy in its inorder successor 4 (smallest key
in the right subtree), then remove 4 from its old spot (its child 5 moves up).

          8                          8
        /   \                      /   \
       3     10                   4     10
      / \      \       ->        / \      \
     1   6      14              1   6      14
        / \                        / \
       4   7                      5   7
        \
         5

  Inorder stays sorted: 1 4 5 6 7 8 10 14
  A leaf is removed directly; a node with one child is replaced by that child.
```

### 📖 When to Use
For maintaining sorted data with efficient search, insert, and delete operations.

### ⏱ Complexity
- Time: O(log N) average, O(N) worst case
- Space: O(N)

---

## 🔥 LeetCode Problems

### Easy
- [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/)
- [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/)

### Medium
- [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
- [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
- [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)
- [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/)
- [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/)

### Hard
- [Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/)
- [BST Iterator II](https://leetcode.com/problems/binary-search-tree-iterator-ii/)

💬 **Discussion**: [LeetCode BST Guide](https://leetcode.com/discuss/general-discussion/657507/)
