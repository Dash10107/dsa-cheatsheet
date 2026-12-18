# Debugging & Stress Testing in Competitive Programming

When you get **WA on Test Case 47**, staring at your code rarely works as fast as finding a tiny counterexample that breaks it. This guide covers a quick verdict checklist, how to run `dsa stress` against a brute-force solution, and the compiler/debug tools worth knowing in contests.

---

## 1. Quick Verdict Checklist (WA, TLE, RTE, MLE)

| Verdict | Python / PyPy3 | C++20 | Java |
| :--- | :--- | :--- | :--- |
| **WA** | Off-by-one indices, integer division with negatives (`//` floors toward $-\infty$), forgetting to reset state between test cases, float precision | `int` overflow (use `long long` / `int64_t`), uninitialized local variables, signed/unsigned comparison, missing `'\n'` between test cases | `int` overflow (use `long`), `Integer` equality with `==` instead of `.equals()`, wrong `Comparator` subtraction overflow (use `Long.compare`) |
| **TLE** | Slow `input()` / `print()` (use `sys.stdin.buffer`), CPython instead of PyPy3, `dict` anti-hash hack, accidental $O(N^2)$ list slicing or `in list` | Using `std::endl` (flushes every line — use `'\n'`), unhashed `unordered_map` on Codeforces (use `CustomHash`), forgetting `-O2` locally | Using `Scanner` (use `FastScanner` / `BufferedReader`), `System.out.println` in a loop (use `PrintWriter` or `StringBuilder`), boxing large arrays as `Integer[]` when `int[]` suffices |
| **RTE** | `RecursionError` (default limit is 1000 — use iterative or `@bootstrap`), `IndexError` on empty input, `KeyError`, division by zero | Out-of-bounds vector/array access, integer division/modulo by zero, stack overflow on huge local arrays or deep recursion | `StackOverflowError` on deep DFS, `ArrayIndexOutOfBoundsException`, `NullPointerException`, `NumberFormatException` on extra whitespace |
| **MLE** | Storing unnecessary intermediate copies/graphs, large recursion stack frames, 2D lists of huge objects | Oversized global/local arrays (`int a[10000][10000]` is ~400 MB), keeping too many copied vectors in DP/BFS states | Object overhead (boxed `Integer[]` uses much more memory than `int[]`), keeping many `HashMap`/`ArrayList` layers in memory |

---

## 2. Finding a Counterexample with `dsa stress`

Differential stress testing generates hundreds of **tiny random inputs**, runs both your fast solution (`sol.py`) and a simple brute-force solution (`brute.py`), and stops on the first mismatch.

### Step-by-step example

Suppose the problem asks for the **maximum sum of a contiguous subarray of length $K$** (with possibly negative numbers).

**1. Generator (`gen.py`) — keep `n` tiny so counterexamples are easy to read:**

```python
import random

n = random.randint(1, 8)
k = random.randint(1, n)
arr = [random.randint(-10, 10) for _ in range(n)]
print(n, k)
print(*arr)
```

**2. Brute-force reference (`brute.py`) — slow, obviously correct:**

```python
n, k = map(int, input().split())
arr = list(map(int, input().split()))
print(max(sum(arr[i : i + k]) for i in range(n - k + 1)))
```

**3. Buggy fast solution (`sol.py`) — initialized `best = 0` instead of `best = cur` (which includes the first window and handles all-negative inputs):**

```python
n, k = map(int, input().split())
arr = list(map(int, input().split()))
cur = sum(arr[:k])
best = 0  # BUG: fails when every window sum is negative
for i in range(k, n):
    cur += arr[i] - arr[i - k]
    best = max(best, cur)
print(best)
```

**4. Run the stress tester:**

With the `dsa-templates` CLI:

```bash
dsa stress \
  --gen "python3 gen.py" \
  --sol "python3 sol.py" \
  --brute "python3 brute.py" \
  --runs 300
```

Or directly from this repository:

```bash
python3 cp-kit/debugging/stress_test.py \
  --gen "python3 gen.py" \
  --sol "python3 sol.py" \
  --brute "python3 brute.py" \
  --runs 300
```

On the first mismatch, the tool prints the failing case, expected output, and actual output, and saves the input to `failing_case.txt` (override with `--save path`):

```text
Mismatch on case #12 (sol rc=0)
--- input ---
3 2
-5 -3 -4
--- expected ---
-7
--- actual ---
0
```

You can also pass `--timeout 2.0` to set the per-process timeout in seconds (default is `5.0` seconds). Note that in the current `stress_test.py`, a timed-out process raises an uncaught `subprocess.TimeoutExpired` and exits with a traceback *before* saving `failing_case.txt`. For compiled C++ or Java binaries, pass their run commands directly (e.g. `--sol "./sol"` or `--sol "java Sol"`).

---

## 3. C++ Sanitizers & Python `stderr` Debugging

### C++ AddressSanitizer & UndefinedBehaviorSanitizer

When you hit a mysterious WA or RTE in C++, compile with sanitizers locally (Linux / macOS / WSL):

```bash
g++ -std=c++20 -O1 -g -Wall -Wextra -fsanitize=address,undefined -fno-omit-frame-pointer sol.cpp -o sol
./sol < input.txt
```

- `-fsanitize=address` catches out-of-bounds reads/writes, use-after-free, and stack/heap buffer overflows with line numbers.
- `-fsanitize=undefined` catches signed integer overflow, division/modulo by zero, invalid shifts, and out-of-bounds array indexing.
- **Remove sanitizers before submitting** — they slow code down and judges reject them.

### Python Debug Printing to `sys.stderr`

Online judges only compare `stdout` against the expected answer, so printing debug values to `stderr` won't cause WA or break piped checks:

```python
import sys

def dbg(*args) -> None:
    print("[DEBUG]", *args, file=sys.stderr)

dbg("window:", left, right, "sum:", cur)
```

Before submitting on tight time limits, remove or guard heavy `dbg(...)` calls inside loops so I/O overhead doesn't cause TLE.

---

## 4. Related Files

- [Stress tester script](https://github.com/Dash10107/dsa-cheatsheet/blob/main/cp-kit/debugging/stress_test.py)
- [Python CP speed guide](./python-cp-speed-guide.md)
- [C++ pitfalls and memory limits](./cpp-pitfalls-and-memory.md)