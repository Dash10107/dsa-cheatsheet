# C++ Beginner Pitfalls, Overflow & Memory Budget Guide

Most lost ACs in C++ contests aren't because the algorithm is wrong — they come from silent 32-bit overflow, Memory Limit Exceeded (MLE), or `endl` flushing. Keep this checklist next to you during every contest.

---

## 1. Silent `int` Overflow Traps (`int` max = $2.14 \cdot 10^9$)

| Buggy Code | Why It Fails (WA) | Safe Fix |
| :--- | :--- | :--- |
| `long long x = a * b;` (when `a, b` are `int`) | Multiplication happens in 32-bit `int` **before** converting to `long long`! | `long long x = 1LL * a * b;` |
| `int sum = accumulate(a.begin(), a.end(), 0);` | Third argument `0` is `int`, so accumulation overflows! | `accumulate(a.begin(), a.end(), 0LL)` |
| `1 << k` for $k \ge 31$ | Signed 32-bit shift is Undefined Behavior! | `1LL << k` or `1ULL << k` |
| `(a - b) % MOD` | Negative in C++ when `a < b` (`-3 % 7 == -3`)! | `((a - b) % MOD + MOD) % MOD` |
| `a.size() - 1` when `a.empty()` | `size()` is unsigned `size_t` → `0 - 1 = 18446744073709551615`! | `static_cast<int>(a.size()) - 1` |

> **Beginner Rule:** If $N \cdot \max(a_i) > 2 \cdot 10^9$, store sums, DP states, distances, and prefix arrays as `long long` (`int64_t`) from line 1.

---

## 2. Memory Limit (MLE) Quick Calculator (256 MB Standard Limit)

Always estimate RAM **before** allocating large 2D arrays or trees:

| Container / Array | Bytes per Element | Safe Max Elements in **256 MB** |
| :--- | :--- | :--- |
| `int` (`int32_t`) | 4 B | ~$6 \cdot 10^7$ (~40M safe with overhead) |
| `long long` (`int64_t`) | 8 B | ~$3 \cdot 10^7$ (~20M safe with overhead) |
| `bool` in `vector<bool>` | 1 bit (packed) | ~$10^9$ |
| `int up[20][200005]` (Binary Lifting) | 4 B × 20 × 200k | **16 MB** (vs **32 MB** if `long long`) |
| `std::set<int>` / `std::map<int,int>` | **~48–64 B per node** | ~$2 \cdot 10^6$ max! |
| `std::unordered_map` | **~48–72 B + bucket table** | Prefer sorted `vector` + `lower_bound` (4–8 B/elem!) |

> **Pro Tip:** Never use `#define int long long` blindly on $N = 2 \cdot 10^5$ problems with Sparse Tables (`20 * N`), Segment Trees (`4 * N`), or `vector<array<int, 26>>` Tries — using `int32_t` for indices and `long long` only for sums cuts RAM in half and speeds up cache performance by ~1.5–2×!

---

## 3. Speed & TLE Traps

- **Never use `endl` inside a loop:** `endl` flushes stdout on every line (10× slower than `'\n'`). Always write `'\n'` (only flush on interactive problems).
- **Always add fast I/O:** `ios::sync_with_stdio(false); cin.tie(nullptr);`
- **Never use `unordered_map` without `CustomHash` on Codeforces:** Anti-hash tests force $O(N^2)$ collisions! Use `safe_map` from [`starter_cpp20.cpp`](../templates/starter_cpp20.cpp) or coordinate compression ([`coord_compress.cpp`](../../utils/coord_compress.cpp)).
- **Pass `vector` / `string` by `const&`:** Passing `vector<int>` by value inside a recursive DFS copies the entire array on every call → instant TLE/MLE!
- **Avoid `vector<vector<int>>` of $2 \cdot 10^5$ tiny inner vectors when possible:** Use `array<int, 2>` / `pair<int, int>` or transposed `up[LOG][N]` layout.
