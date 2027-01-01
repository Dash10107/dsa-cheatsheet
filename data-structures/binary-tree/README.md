# Binary Tree

## Visual Diagram (Traversal Orders)

```text
          1
         / \
        2   3
       / \   \
      4   5   6

  Preorder    (node, left, right):  1 2 4 5 3 6
  Inorder     (left, node, right):  4 2 5 1 3 6
  Postorder   (left, right, node):  4 5 2 6 3 1
  Level order (row by row, BFS):    1 | 2 3 | 4 5 6
```

### 📖 When to Use
For hierarchical data representation and tree traversal problems.

### ⏱ Complexity
- Time: O(N) for traversal
- Space: O(H) where H is height

---

## 🔥 LeetCode Problems

### Easy
- [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
- [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/)

### Medium
- [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
- [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)
- [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/)
- [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)
- [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)

### Hard
- [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)
- [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)

💬 **Discussion**: [LeetCode Binary Tree Guide](https://leetcode.com/discuss/general-discussion/657507/)
