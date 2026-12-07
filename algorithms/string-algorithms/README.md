# String Algorithms (KMP, Z-Algorithm, Double Rolling Hash & Manacher)

Linear-time and $O(1)$-query string matching, substring comparison, and palindrome algorithms engineered for both interviews and adversarial Codeforces test cases.

## When to Use (Recognition Signals)

| Problem Clue | Algorithm | Time Complexity |
| :--- | :--- | :--- |
| Pattern matching, borders, smallest period of a string (`n - pi[n-1]`) | **KMP (`prefix_function`)** | $O(N + M)$ |
| Longest common prefix of every suffix `s[i:]` with `s` | **Z-Algorithm (`z_function`)** | $O(N)$ |
| $O(1)$ substring equality, lexicographical comparison (with BS), longest duplicate substring | **Anti-Hack Double Rolling Hash** | $O(N)$ build, $O(1)$ query |
| Longest palindromic substring or count all palindromic substrings ($N \le 10^6$) | **Manacher's Algorithm** | $O(N)$ |

## Common Pitfalls & Edge Cases

- **Single fixed-base rolling hash WILL get hacked on Codeforces:** Thue-Morse strings break deterministic single-modulus hashes (e.g., `base = 31, mod = 10^9 + 7`). Always use **two independent moduli** (`10^9 + 7` and `10^9 + 9`) plus a **randomized per-run base** (`mt19937` / `random.randint`).
- **Character mapping in hashing:** Map `'a' -> 1` (or `ord(c)` directly), **never** `'a' -> 0`! Otherwise `"a"`, `"aa"`, and `"aaa"` all hash to `0`.
- **Manacher odd vs even:** Transforming `"abba"` to `"#a#b#b#a#"` unifies odd and even palindromes cleanly into a single array of radii `p`, where `p[i]` equals the exact length of the palindrome centered at `i` in the original string.
- **KMP separator:** When searching `pattern` inside `text` via `pattern + '#' + text`, pick a sentinel `#` guaranteed not to appear in either string (or run the streaming KMP search without concatenation).

## Templates

- **Python:** [`template.py`](./template.py) (`prefix_function`, `kmp_search`, `z_function`, `DoubleRollingHash`, `manacher`)
- **C++20:** [`template.cpp`](./template.cpp) (full C++20 parity with `mt19937_64` randomized base)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Core Practice
- [28. Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) (Easy — KMP / Z)
- [214. Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) (Hard — KMP / Manacher)
- [1392. Longest Happy Prefix](https://leetcode.com/problems/longest-happy-prefix/) (Hard — KMP prefix function)
- [CSES — String Matching](https://cses.fi/problemset/task/1753) (KMP / Z)
- [CSES — Longest Palindrome](https://cses.fi/problemset/task/1111) (Manacher)

### Hard & Competitive Programming
- [1044. Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) (Hard — Binary Search + Double Rolling Hash)
- [2223. Sum of Scores of Built Strings](https://leetcode.com/problems/sum-of-scores-of-built-strings/) (Hard — Z-Algorithm)
- [3031. Minimum Time to Revert Word to Initial State II](https://leetcode.com/problems/minimum-time-to-revert-word-to-initial-state-ii/) (Hard — Z-Algorithm)
- [Codeforces 126B — Password](https://codeforces.com/problemset/problem/126/B) (1700 — KMP / Z)
- [Codeforces 271D — Good Substrings](https://codeforces.com/problemset/problem/271/D) (1800 — Double Rolling Hash)
