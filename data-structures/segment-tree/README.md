# Segment Tree (Iterative Monoid & Lazy Propagation)

A Segment Tree maintains any associative aggregate over array intervals in $O(\log N)$ per update and query—even when the operation is **non-invertible** (`min`, `max`, `gcd`) or **non-commutative** (maximum subarray sum, matrix products, modular prefix counts as in LC 3525).

## Visual Diagram (Iterative 1-Indexed Layout)

```text
Iterative 1-indexed Segment Tree (tree[1..2*size-1], tree[0] unused)
Example: arr = [2, 1, 5, 3, 4], merge = min, identity = INF  (size = 8)

                               [1]
                            min = 1
                +---------------+---------------+
                |                               |
               [2]                             [3]
            min = 1                         min = 4
        +-------+-------+               +-------+-------+
        |               |               |               |
       [4]             [5]             [6]             [7]
    min = 1         min = 3         min = 4        min = INF
    +---+---+       +---+---+       +---+---+       +---+---+
    |       |       |       |       |       |       |       |
   [8]     [9]    [10]    [11]    [12]    [13]    [14]    [15]
    2       1       5       3       4      INF     INF     INF
  a[0]    a[1]    a[2]    a[3]    a[4]    (pad)   (pad)   (pad)

Flat array layout (parent(i) = i >> 1, children(i) = 2*i and 2*i + 1):
  idx :   0  |  1    2    3    4    5    6    7  |  8   9  10  11  12  13   14   15
  val :  [-] |  1    1    4    1    3    4   INF |  2   1   5   3   4  INF  INF  INF
                ^                                   ^
              root                               a[0..4] + identity padding

Bottom-up query(left=1, right=4) -> [l_idx, r_idx] = [9, 12]:
  step 1: l=9  (odd)  -> res_l = merge(res_l, tree[9]),  l = 10   (covers a[1])
          r=12 (even) -> res_r = merge(tree[12], res_r), r = 11   (covers a[4])
          shift: l = 10 >> 1 = 5, r = 11 >> 1 = 5
  step 2: l=5  (odd)  -> res_l = merge(res_l, tree[5]),  l = 6    (covers a[2..3])
          r=5  (odd)  -> skip
          shift: l = 6 >> 1 = 3,  r = 5 >> 1 = 2  -> stop (l > r)
  return merge(res_l, res_r) = merge(merge(tree[9], tree[5]), tree[12]) = 1
```

## When to Use (Recognition Signals)

- **Point update + non-invertible range query** (`min`, `max`, `gcd`, max subarray sum, custom monoid) → **`IterativeSegmentTree`** (2–3× faster than recursive, zero stack overhead).
- **Range update + Range query** (`range_add`, `range_assign`, `range_sum`, `range_min`, `range_max`) → **`LazySegmentTree`**.
- **Walking on the tree (`first index >= l with value >= x`)** in $O(\log N)$ instead of $O(\log^2 N)$ binary search + query.

## Complexity Cheat Table

| Variant & Operation | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| Build | $O(N)$ | $O(N)$ (`2 * size` iterative, `4 * N` recursive) |
| Point update / Range query (`IterativeSegmentTree`) | $O(\log N)$ | $O(N)$ |
| Range add / Range assign / Range query (`LazySegmentTree`) | $O(\log N)$ | $O(N)$ |

## Common Pitfalls & Edge Cases

- **Non-commutative merge order in Iterative Segment Tree:** Always maintain separate `res_left` and `res_right` accumulators (`res_left = merge(res_left, tree[l])`, `res_right = merge(tree[r], res_right)`), then return `merge(res_left, res_right)`! Merging into a single accumulator breaks non-commutative monoids (like max subarray sum or matrix multiplication).
- **Assign vs Add lazy-tag precedence:** When supporting both `range_assign` and `range_add` on the same node, applying an assignment **clears** any pending `lazy_add`, whereas applying an add increments `lazy_assign` if an assignment tag is active (or `lazy_add` otherwise). Always push `has_assign` before `lazy_add`.
- **Use a boolean `has_assign` flag** instead of a sentinel like `lazy_assign = 0` or `-1`, because assigning `0` or `-1` is a valid update!

## Templates

- **Python:** [`template.py`](./template.py) (`IterativeSegmentTree` + `LazySegmentTree`)
- **C++20:** [`template.cpp`](./template.cpp) (`IterativeSegmentTree<T, Merge>` + `LazySegmentTree`)
- **Java:** [`Template.java`](./Template.java) (`SegTree` monoid and `LazySegTree` range add)

## Curated Problem Ladder

### Core Practice
- [CSES — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649)
- [CSES — Range Updates and Sums](https://cses.fi/problemset/task/1735) (Range add + Range assign + Range sum)
- [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) (Medium)

### Hard & Competitive Programming
- [2213. Longest Substring of One Repeating Character](https://leetcode.com/problems/longest-substring-of-one-repeating-character/) (Hard — custom monoid SegTree)
- [3525. Find X Value of Array II](https://leetcode.com/problems/find-x-value-of-array-ii/) (Hard — non-commutative modular product monoid)
- [2916. Subarrays Distinct Element Sum of Squares II](https://leetcode.com/problems/subarrays-distinct-element-sum-of-squares-ii/) (Hard — Lazy SegTree)
- [Codeforces EDU — Segment Tree, Part 1 & Part 2](https://codeforces.com/edu/course/2/lesson/4)
- [Codeforces 339D — Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D) (1700)
