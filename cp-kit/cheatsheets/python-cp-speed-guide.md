# Python / PyPy3 Competitive Programming Speed Guide

Practical optimizations that routinely turn TLE into AC on $N = 2 \cdot 10^5$ Codeforces and CSES problems without switching languages.

## 1. Bulk Fast I/O & Single-Write Output

```python
import sys

# Fastest: read entire stdin once and map ints at C-speed
data = list(map(int, sys.stdin.buffer.read().split()))
# ...
out = []
# collect answers as strings or ints
sys.stdout.write("\n".join(map(str, out)) + "\n")
```

- Avoid calling `print()` inside a $2 \cdot 10^5$ loop (flush overhead dominates runtime).
- Prefer `sys.stdin.buffer.read().split()` over `input()` when reading large numeric tables.

## 2. Transpose 2D Tables & Alias Inner Lists

When building DP tables or Binary Lifting tables (`LOG x N`), store **`up[j][node]`** instead of **`up[node][j]`**:

```python
# Fast: 18 outer lists, C-level cache-friendly inner loops, aliased references
up = [[0] * (n + 1) for _ in range(LOG)]
for j in range(1, LOG):
    prev = up[j - 1]
    curr = up[j]
    for i in range(1, n + 1):
        curr[i] = prev[prev[i]]
```

Why this is 3–5× faster in Python/PyPy:
1. Allocating 18 lists of size $2 \cdot 10^5$ beats allocating $2 \cdot 10^5$ tiny lists of size 18 (huge GC & memory savings).
2. Aliasing `prev = up[j - 1]` and `curr = up[j]` eliminates double indexing inside the inner loop.

## 3. Flat-List BFS & Iterative Post-Order DFS

For tree traversals where every node is visited once, a plain Python `list` is faster than `collections.deque` (and avoids `popleft` calls):

```python
depth = [0] * (n + 1)
order = [1]
for u in order:
    d = depth[u] + 1
    for v in tree[u]:
        depth[v] = d
        order.append(v)

# Bottom-up tree DP: iterate reversed(order) — zero recursion!
for u in reversed(order):
    ...
```

## 4. Instant Bit Jumps with `int.bit_length()`

Instead of looping over all 20 bits during Binary Lifting jumps:

```python
while k:
    j = k.bit_length() - 1
    u = up[j][u]
    k ^= 1 << j
```

## 5. Defend Against Hash-Collision Hacks (`dict` / `set`)

Python's `int` hash is the identity function (`hash(x) == x`), which can be forced into $O(N^2)$ collisions on Codeforces in **PyPy3**.

```python
import random

SALT = random.getrandbits(31)
seen = set()
seen.add(x ^ SALT)
```

Or use `sorted()` / coordinate compression when ordering suffices.

## 6. Avoid Hidden PyPy Traps

- **No recursive DFS on deep trees** ($N = 2 \cdot 10^5$ line graph): use iterative `order` / `reversed(order)` or the `@bootstrap` generator trampoline from [`starter_fast_io.py`](../templates/starter_fast_io.py).
- **Avoid mixing `int` and `float` (`float('inf')`)** in tight DP arrays — use `INF = 10**18` so PyPy keeps the list specialized as unboxed integers.
- **Avoid `tuple` keys in hot loops** — pack `(u, v)` into a single integer `u * M + v` or `(u << 20) | v`.
