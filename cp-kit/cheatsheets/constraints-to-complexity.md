# Constraints to Time Complexity

Read the constraints before choosing an algorithm. They are the problem setter telling you which complexities are intended to pass — and, just as usefully, which ones are not.

## The rule of thumb

Most judges run roughly **10^7–10^8 simple operations per second** in C++ and **10^6–10^7 per second** in Python (PyPy, simple loops; built-ins and NumPy-style bulk operations are far faster per element). So:

1. Estimate the operation count of your approach at the maximum constraints.
2. Multiply by the number of test cases if the sum of `n` over tests is not bounded.
3. Leave a safety factor: constants, cache behaviour, and slower judges all eat margin.

If the estimate is within about 10x of the limit, think harder. If it is 100x over, the approach is wrong, not merely unoptimised.

## The table

| Constraint on `n` | Target complexity | Typical techniques |
| --- | --- | --- |
| `n <= 10` | `O(n!)`, `O(2^n * n)` | permutations, backtracking with pruning |
| `n <= 20` | `O(2^n * n)`, `O(2^n * n^2)` | bitmask DP, meet-in-the-middle (up to ~34) |
| `n <= 100` | `O(n^3)`, `O(n^3 log n)` | Floyd–Warshall, interval DP, Gaussian elimination |
| `n <= 500` | `O(n^3)` (C++), `O(n^2 log n)` | DP over pairs, matrix multiplication |
| `n <= 2,000` | `O(n^2)` | quadratic DP, pairwise checks |
| `n <= 10^5` | `O(n log n)`, `O(n sqrt n)` | sorting, binary search, segment tree, Mo's algorithm |
| `n <= 10^6` | `O(n log n)` (C++), `O(n)` | sieve, two pointers, hashing, prefix sums |
| `n <= 10^7` | `O(n)` with small constants | linear scan, counting sort, fast I/O matters |
| `n <= 10^9` / `10^18` | `O(log n)`, `O(sqrt n)`, `O(1)` | binary search on answer, formulas, matrix exponentiation, divisor enumeration |

Values matter as well as counts: `a[i] <= 10^6` invites a frequency array or sieve even when `n` is small, and `a[i] <= 10^9` usually means coordinate compression before any value-indexed structure.

## Worked examples

### Example 1: `n <= 2 * 10^5`, count pairs with `a[i] + a[j] <= K`

Checking every pair is `O(n^2)` ≈ 4 * 10^10 — far too slow in any language. Sorting plus two pointers is `O(n log n)` ≈ 2 * 10^5 * 18 ≈ 3.6 * 10^6 comparisons, which passes comfortably. The constraint `2 * 10^5` is the classic signal for "sort, then sweep".

### Example 2: `n <= 18`, visit every city exactly once, minimise cost

`18!` permutations is hopeless, but `2^18 * 18` ≈ 4.7 * 10^6 states/transitions for bitmask DP is fine. A constraint near 15–20 almost always means bitmask DP or meet-in-the-middle.

### Example 3: `n <= 10^5`, `q <= 10^5` range-sum queries with point updates

Answering each query by scanning is `O(n q)` = 10^10. A Fenwick tree gives `O((n + q) log n)` ≈ 2 * 10^5 * 17 ≈ 3.4 * 10^6 operations. When both `n` and `q` are large, expect a data structure with logarithmic operations.

## Python vs C++

The same table applies, shifted by roughly one row:

- An `O(n^2)` Python solution is realistic up to about `n = 2,000–5,000` (4–25 million inner iterations is already several seconds); prefer `O(n log n)` built-ins (`sort`, `bisect`, `heapq`) which run at C speed.
- `O(n sqrt n)` and `O(n log n)` with Python-level loops are fine to about `n = 10^5`; beyond that, lean on built-ins, arrays, and fast input. See [python-cp-speed-guide.md](python-cp-speed-guide.md).
- Recursion depth and per-call overhead make deep divide-and-conquer riskier in Python; iterative versions and `sys.setrecursionlimit` help.
- In C++, `O(n log n)` at `n = 10^6` and `O(n^2)` at `n = 5,000` are routine; watch memory instead — a `10^4 x 10^4` `int` table is 400 MB and will MLE before it TLEs.

## Memory is a constraint too

| Structure | Memory |
| --- | --- |
| `int[10^6]` | 4 MB |
| `int[10^7]` | 40 MB |
| `int[5000][5000]` | 100 MB |
| `long long[10^6]` | 8 MB |
| adjacency list, `m = 10^6` edges | ~16–24 MB |

A DP table that fits time-wise can still exceed a 256 MB limit; rolling arrays (`dp[2][n]` instead of `dp[n][n]`) are the standard fix when transitions only look one row back.

## Pitfalls

- **Sum over test cases.** If `t` test cases each allow `n <= 10^5` but the sum is not bounded, budget for `t * n`, and clear per-test structures in `O(n)`, not `O(maxA)`.
- **Hidden constants.** `O(n log n)` with a hash map per element can lose to `O(n sqrt n)` with simple arrays. Big-O picks the algorithm; constants decide close calls.
- **Log factors stack.** Binary search (`log`) around a check that sorts (`n log n`) is `O(n log^2 n)` — usually fine, but count it.
- **Value constraints are hints.** `a[i] <= 30` suggests bit tricks; `a[i] <= 10^6` suggests sieve/frequency arrays; small `k` suggests bounded knapsack or `O(n k)` DP.
- **The intended solution fits with room to spare.** If your approach only just fits the table, there is probably a cleaner one the setter had in mind.
