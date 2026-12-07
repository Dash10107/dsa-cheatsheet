# Bitmask Tricks & Idioms Cheatsheet

High-frequency bit operations used in Bitmask DP, Fenwick Trees, XOR Tries, and subset enumeration.

## Core Bit Operations

| Operation | Expression | Notes |
| :--- | :--- | :--- |
| Check $i$-th bit | `(x >> i) & 1` | Returns `0` or `1` |
| Set $i$-th bit | `x \| (1 << i)` | Use `1LL << i` in C++ for $i \ge 31$ |
| Clear $i$-th bit | `x & ~(1 << i)` | |
| Toggle $i$-th bit | `x ^ (1 << i)` | |
| Lowest set bit (value) | `x & -x` | Core of Fenwick Tree (`lowbit`) |
| Clear lowest set bit | `x & (x - 1)` | Brian Kernighan's trick |
| Power of two check | `x > 0 and (x & (x - 1)) == 0` | |
| Highest set bit index | Python: `x.bit_length() - 1` / C++20: `std::bit_width(x) - 1` | Undefined for `x == 0` |
| Popcount (set bits) | Python: `x.bit_count()` / C++20: `std::popcount(x)` | Requires Python 3.10+ / C++20 `<bit>` |
| Trailing zeros | Python: `(x & -x).bit_length() - 1` / C++20: `std::countr_zero(x)` | |

## Enumerating All Non-Empty Submasks in $O(3^N)$ Total

When iterating over every submask of every mask $0 \dots 2^N - 1$, total inner iterations across the entire algorithm are $\sum_{k=0}^{N} \binom{N}{k} 2^k = 3^N$:

```python
for mask in range(1 << n):
    sub = mask
    while sub:
        # process submask `sub` and complement `mask ^ sub`
        sub = (sub - 1) & mask
```

```cpp
for (int mask = 0; mask < (1 << n); ++mask) {
    for (int sub = mask; sub > 0; sub = (sub - 1) & mask) {
        // process submask `sub` and complement `mask ^ sub`
    }
}
```

## Gosper's Hack (All $N$-bit Masks with Exactly $K$ Set Bits)

```python
def iter_k_bit_masks(n: int, k: int):
    if k == 0:
        yield 0
        return
    mask = (1 << k) - 1
    limit = 1 << n
    while mask < limit:
        yield mask
        c = mask & -mask
        r = mask + c
        mask = (((r ^ mask) >> 2) // c) | r
```

## Sum Over Subsets (SOS) DP Skeleton — $O(N \cdot 2^N)$

Computes `sos[mask] = sum(a[sub] for all sub ⊆ mask)`:

```python
sos = a[:]
for bit in range(n):
    step = 1 << bit
    for mask in range(1 << n):
        if mask & step:
            sos[mask] += sos[mask ^ step]
```

## Common Pitfalls

- **C++ 32-bit shift overflow:** `1 << 31` is undefined behavior for signed `int`; always write `1LL << i` or `1ULL << i`.
- **Operator precedence:** Bitwise `&`, `|`, `^` have **lower** precedence than `==`, `!=`, `<` in both Python and C++. Always parenthesize: `(mask & (1 << i)) != 0`.
