# Strings

### 📖 When to Use
For text processing, pattern matching, and character manipulation.

### ⏱ Complexity
- Time: O(N) for most operations
- Space: O(N)

---

## 🔥 LeetCode Problems

### Easy
- [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/)

### Medium
- [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [Group Anagrams](https://leetcode.com/problems/group-anagrams/)
- [Valid Anagram](https://leetcode.com/problems/valid-anagram/)

### Hard
- [Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/)
- [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)

💬 **Discussion**: [LeetCode Strings Guide](https://leetcode.com/discuss/general-discussion/657507/)

---

## ⚠️ Common Pitfalls

- **Building strings with `+=` in a loop:** Strings are immutable in Python/Java, so repeated concatenation can be O(N²) — collect pieces in a list / `StringBuilder` and join once at the end.
- **Assuming a fixed alphabet:** A 26-slot frequency array breaks on uppercase, digits, spaces, or Unicode — size the array for the actual character set, or use a hash map.
- **Comparing with `==` in Java:** `==` compares references, not contents; use `.equals(...)` (and watch for `null`).
- **Forgetting to normalize case / non-alphanumerics:** Palindrome and anagram checks usually need lowercasing and filtering first — decide this from the problem statement, not by habit.
- **Sliding-window counts going stale:** When the left pointer moves, decrement/remove the outgoing character's count before checking the window condition, or the window looks valid when it is not.
- **Substring copies in loops:** Slicing inside a loop (`s[i:]`, `substring`) copies O(N) characters each time and can turn an O(N) scan into O(N²) — pass indices instead where possible.
