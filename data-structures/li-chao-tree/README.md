# Li Chao Tree (Dynamic Convex Hull Trick)

A **Li Chao Tree** is a segment tree over the $x$-coordinate domain that maintains a set of linear functions $f_i(x) = m_i x + b_i$ and answers online minimum (or maximum) point evaluation queries in $O(\log X)$ time, where $X = \text{hi} - \text{lo} + 1$ is the coordinate span.

Unlike the standard deque/stack Convex Hull Trick, a Li Chao Tree requires **no monotonicity** on inserted slopes $m_i$ and **no monotonicity** on query coordinates $x$.

## When to Use (Recognition Signals)

- **DP optimization of the form** $\text{dp}[i] = \min_{j < i} (m_j \cdot x_i + b_j) + c_i$ where neither slopes $m_j$ nor query points $x_i$ are sorted.
- **Online `add_line(m, b)` and `query(x)`** interleaved in arbitrary order over large integer coordinates ($x \in [-10^9, 10^9]$).
- **Dynamic / sparse coordinate range** where allocating a dense array of size $X$ is impossible — sparse node allocation creates at most **1 new node per `add_line`**.

## Complexity Cheat Table

| Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| `add_line(m, b)` | $O(\log X)$ amortized ($O(N + \log X)$ worst-case on C++ `std::vector` reallocation; call `reserve()` to avoid) | $O(1)$ new nodes per insertion ($O(N)$ total) |
| `query(x)` | $O(\log X)$ worst-case | $O(1)$ auxiliary |

Here $X = \text{hi} - \text{lo} + 1$ (e.g., $\approx 2 \cdot 10^9 \implies \approx 31$ steps).

## Common Pitfalls & Edge Cases

- **64-bit integer overflow in C++:** When $|m|, |x| \le 10^9$ and $|b| \le 10^{18}$, `m * x + b` can reach $\pm 2 \cdot 10^{18}$ (and even larger if $|m| > 10^9$). Evaluate `static_cast<__int128>(m) * x + b` inside `eval()` so comparisons at `l`, `mid`, `r` never overflow `long long`. `query(x)` returns `long long` and throws `std::overflow_error` if the final optimum falls outside `[LLONG_MIN, LLONG_MAX]`.
- **Overflow-safe negative coordinate midpoint:** In C++, `(l + r) / 2` truncates toward zero and can infinite-loop when `l < 0` (e.g., `l = -3, r = -2` gives `mid = -2`), while `l + (r - l) / 2` can overflow `r - l` on wide intervals like `[-1, LLONG_MAX]`. Always use `std::midpoint(l, r)` from `<numeric>` in C++20 (or `(l + r) >> 1` in Python), which floors toward `l` without overflow.
- **Coordinate bounds vs. compression:** A sparse Li Chao Tree over `[-10^9, 10^9]` handles online queries directly. If all query $x$-coordinates are known offline, you can instead coordinate-compress `xs` into dense ranks `[0, Q - 1]` for a smaller $\log Q$ constant factor — just remember that the segment tree indexes ranks `[l, r]`, while `eval(line, x)` **must** evaluate at the original coordinate `xs[mid]` (and `xs[l]`, `xs[r]`, `xs[q]`), not the rank index.
- **Empty tree sentinel:** Querying before any line is inserted returns `INF` (for `minimize=True`) or `-INF` (for `minimize=False`). Never compare against `INF` once the tree is non-empty — initialize `res` from the root node's line.
- **Min vs. Max queries:** Pass `minimize=False` (or negate `(m, b)` on insertion and negate the returned value on query).

## Templates

- **Python:** [`template.py`](https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/li-chao-tree/template.py) (`LiChaoTree`)
- **C++20:** [`template.cpp`](https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/li-chao-tree/template.cpp) (`LiChaoTree`)
- **Java:** Tracked as a `good first issue` — contributions welcome!

## Curated Problem Ladder

### Core Practice
- [Library Checker — Line Add Get Min](https://judge.yosupo.jp/problem/line_add_get_min) (Direct online `add_line` + `query`)
- [CSES — Monster Game I](https://cses.fi/problemset/task/2084) (Monotonic slopes; solvable with CHT or Li Chao Tree)
- [CSES — Monster Game II](https://cses.fi/problemset/task/2085) (Non-monotonic slopes — classic Li Chao Tree)

### Hard & Competitive Programming
- [AtCoder DP Contest Z — Frog 3](https://atcoder.jp/contests/dp/tasks/dp_z)
- [Codeforces 319C — Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C) (1900)
- [Codeforces 932F — Escape Through Leaf](https://codeforces.com/problemset/problem/932/F) (2700 — Li Chao Tree + Small-to-Large / Merging)
- [Codeforces 1083E — The Fair Nut and Rectangles](https://codeforces.com/problemset/problem/1083/E) (2400)
