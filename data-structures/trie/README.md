# Trie (Prefix Tree & Binary XOR Trie)

A Trie stores strings or fixed-width integers by sharing common prefixes (characters or bits from MSB to LSB), enabling prefix queries and greedy bit-by-bit maximum/minimum XOR queries in $O(L)$ or $O(B)$ time.

## Visual Diagrams (Node Branching)

### Prefix Trie

```text
After inserting: "app", "apple", "apply"
Each node shows [p = prefix_count, w = word_count]; '*' marks a word end.

(root) [p=3, w=0]
  |
  'a' --> [p=3, w=0]
            |
            'p' --> [p=3, w=0]
                      |
                      'p' --> [p=3, w=1]*   ("app")
                                |
                                'l' --> [p=2, w=0]
                                          |-- 'e' --> [p=1, w=1]*  ("apple")
                                          '-- 'y' --> [p=1, w=1]*  ("apply")
```

### Binary XOR Trie

```text
5-bit example after inserting {3, 5, 10, 25}  (MSB -> LSB, node stores [cnt])
  3 = 00011    5 = 00101    10 = 01010    25 = 11001

bit:  4       3       2       1       0
(root)
 [4]--0--[3]--0--[2]--0--[1]--1--[1]--1--[1]  (3  = 00011)
  |       |       |
  |       |       '---1--[1]--0--[1]--1--[1]  (5  = 00101)
  |       |
  |       '---1--[1]--0--[1]--1--[1]--0--[1]  (10 = 01010)
  |
  '---1--[1]--1--[1]--0--[1]--0--[1]--1--[1]  (25 = 11001)  <-- max_xor(5)

Greedy query: max_xor(5)  [5 = 0 0 1 0 1]  (prefer opposite bit with cnt > 0)
  bit 4 (b=0): want 1 -> FOUND  (take 1, ans = 1____)
  bit 3 (b=0): want 1 -> FOUND  (take 1, ans = 11___)
  bit 2 (b=1): want 0 -> FOUND  (take 0, ans = 111__)
  bit 1 (b=0): want 1 -> miss   (take 0, ans = 1110_)
  bit 0 (b=1): want 0 -> miss   (take 1, ans = 11100)
  => 5 ^ 25 = 11100 (binary) = 28
```

## When to Use (Recognition Signals)

- **Prefix Trie:** Autocomplete, dictionary search with wildcards, word counts by prefix, Word Search II, replacing words by shortest prefix ($N$ words, total length $\sum |s_i| \le 10^6$).
- **Binary XOR Trie:**
  - *"Find the maximum/minimum XOR of `x` with any element in a dynamic multiset"*
  - *"Maximum subarray XOR"* (insert prefix XORs into a Binary XOR Trie)
  - *"Sliding-window max XOR"* (use `insert` + `remove` with reference counts `cnt`)
  - *"Count elements `y` such that `x ^ y < limit`"*

## Complexity Cheat Table

| Variant & Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Prefix Trie `insert` / `search` / `starts_with` / `erase` | $O(\|s\|)$ | $O(\Sigma \cdot \text{nodes})$ (or $O(\text{nodes})$ w/ hash map) |
| Binary XOR Trie `insert` / `remove` | $O(B)$ | $O(N \cdot B)$ |
| Binary XOR Trie `max_xor` / `min_xor` / `count_xor_less_than` | $O(B)$ | $O(1)$ auxiliary |

Here $B$ is the bit-width (typically `30` for $0 \le x < 2^{30}$, or `60` for 64-bit values).

## Common Pitfalls & Edge Cases

- **Never delete nodes eagerly in Binary XOR Trie** — store a subtree count `cnt` on each node and check `child.cnt > 0` before descending. This makes `remove(x)` trivial and bug-free in sliding-window XOR problems.
- **Querying an empty XOR Trie** — guard with `if root.cnt == 0` (return `-1` or raise).
- **MSB-first traversal** — always iterate bits from `max_bit` down to `0`, never LSB-first.
- **Memory in C++:** Prefer a flat pool `vector<array<int, 2>>` over `new Node()` pointers to avoid pointer-chasing and heap fragmentation under tight ML/TL.

## Templates

- **Python:** [`template.py`](./template.py) (`Trie` + `BinaryXorTrie`)
- **C++20:** [`template.cpp`](./template.cpp) (flat-pool `Trie` + `BinaryXorTrie`)
- **Java:** [`Template.java`](./Template.java) (`Trie` + `BinaryXorTrie`)

## Curated Problem Ladder

### Easy / Medium (Prefix Trie)
- [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) (Medium)
- [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) (Medium)
- [421. Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) (Medium)
- [648. Replace Words](https://leetcode.com/problems/replace-words/) (Medium)

### Hard & Competitive Programming (Binary XOR Trie)
- [212. Word Search II](https://leetcode.com/problems/word-search-ii/) (Hard)
- [1707. Maximum XOR With an Element From Array](https://leetcode.com/problems/maximum-xor-with-an-element-from-array/) (Hard)
- [1803. Count Pairs With XOR in a Range](https://leetcode.com/problems/count-pairs-with-xor-in-a-range/) (Hard)
- [2935. Maximum Strong Pair XOR II](https://leetcode.com/problems/maximum-strong-pair-xor-ii/) (Hard — sliding window + `remove`)
- [3845. Maximum Subarray XOR with Bounded Range](https://leetcode.com/problems/maximum-subarray-xor-with-bounded-range/) (Hard — prefix XOR + lazy deletion)
- [Codeforces 706D — Vasiliy's Multiset](https://codeforces.com/problemset/problem/706/D) (1800)
