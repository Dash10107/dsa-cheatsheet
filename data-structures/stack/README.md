# Stack

### 📖 When to Use
For LIFO operations, expression evaluation, and backtracking.

### ⏱ Complexity
- Time: O(1) push/pop/peek
- Space: O(N)

---

## Common pitfalls

- **Popping or peeking an empty stack:** Calling `pop()` or `top()`/`peek()` before checking `if stack:` (`!st.empty()`) throws an `IndexError`/`EmptyStackException` or triggers undefined behavior (`RE`). Guard every read and removal with a non-empty check.
- **Missing the final empty-stack check:** In bracket matching or balance validation, returning `True` right after the loop accepts unclosed openers like `"((("` (`WA`). Always check `return not stack` (`st.empty()`) at the end.
- **Wrong strictness in monotonic stack comparisons:** Mixing up `<` and `<=` (or `>` and `>=`) while popping keeps equal neighbors in the wrong order or pops duplicates too early, corrupting next-greater or histogram spans (`WA`). Verify whether duplicates belong before or after the current element, and push indices rather than values when widths matter.
- **Reusing strict $O(N^2)$ rescans inside a loop:** Falling back to scanning the stack linearly instead of maintaining a monotonic invariant degrades time to $O(N^2)$ (`TLE`) on large inputs like `Daily Temperatures` or `Largest Rectangle in Histogram`. Each element should be pushed and popped at most once.
- **Hitting Python recursion depth on DFS/backtracking:** Deep recursive calls fail with `RecursionError` around ~1,000 frames (`RE`) on skewed trees or long chains. Convert the recursion to an explicit iterative stack when depth can grow up to $O(N)$.

---

## 🔥 LeetCode Problems

### Easy
- [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
- [Min Stack](https://leetcode.com/problems/min-stack/)

### Medium
- [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)
- [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
- [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)
- [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/)
- [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)

### Hard
- [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/)

💬 **Discussion**: [LeetCode Stack Guide](https://leetcode.com/discuss/general-discussion/657507/)
