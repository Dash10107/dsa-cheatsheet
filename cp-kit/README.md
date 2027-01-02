# Competitive Programming Battle Kit (`cp-kit`)

Practical, copy-paste-ready contest templates, debugging harnesses, and language-specific performance guides distilled from real Codeforces, CSES, and LeetCode Hard contests.

## Contents

| File | Purpose |
| :--- | :--- |
| [templates/starter_fast_io.py](./templates/starter_fast_io.py) | Contest-ready Python / PyPy3 starter: bulk fast I/O, anti-hack XOR key wrapper, `@bootstrap` recursion trampoline |
| [templates/starter_cpp20.cpp](./templates/starter_cpp20.cpp) | Contest-ready C++20 starter: fast I/O, `splitmix64` `CustomHash`, guarded GNU PBDS `ordered_set`, `-DLOCAL` debug macro |
| [templates/StarterFastIO.java](./templates/StarterFastIO.java) | Contest-ready Java 21 starter: byte-buffered `FastScanner`, `StringBuilder` output, and fast I/O helpers |
| [debugging/stress_test.py](./debugging/stress_test.py) | Automated stress tester comparing an optimized solution against a brute-force reference on random tests |
| [cheatsheets/python-cp-speed-guide.md](./cheatsheets/python-cp-speed-guide.md) | Proven PyPy3 / CPython3 techniques to pass $N = 2 \cdot 10^5$ tight TL problems without switching to C++ |
| [cheatsheets/bitmask-tricks.md](./cheatsheets/bitmask-tricks.md) | Essential bit operations, $O(3^N)$ submask enumeration, Gosper's hack, and Python vs C++20 `<bit>` reference |
| [cheatsheets/debugging-and-stress-testing.md](./cheatsheets/debugging-and-stress-testing.md) | Quick WA/TLE/RTE/MLE checklist, `dsa stress` walkthrough, C++ sanitizers, and Python `stderr` debugging |
| [cheatsheets/constraints-to-complexity.md](./cheatsheets/constraints-to-complexity.md) | Map constraint sizes to target time complexity, with Python vs C++ guidance and memory notes |
| [cheatsheets/modular-arithmetic.md](./cheatsheets/modular-arithmetic.md) | Safe modular add/subtract/multiply, binary exponentiation, modular inverses, and integer-overflow traps in Python, C++20, and Java |
| [cheatsheets/string-hashing-guide.md](./cheatsheets/string-hashing-guide.md) | Polynomial rolling hashes, birthday-paradox collision math, double hashing, randomized bases, and Python/C++/Java anti-hash guides |
| [cheatsheets/interactive-problems-guide.md](./cheatsheets/interactive-problems-guide.md) | Survival guide for interactive problems: stdout flushing, query budgets, and local FIFO/pipe testing |
| [cheatsheets/cpp-stl-comparators-and-pbds.md](./cheatsheets/cpp-stl-comparators-and-pbds.md) | Custom comparator rules, `priority_queue` ordering, GNU PBDS ordered sets, duplicate keys, and `multiset` behavior |

## Quick Usage

### Running the Stress Tester

```bash
python3 cp-kit/debugging/stress_test.py \
  --gen "python3 gen.py" \
  --sol "python3 sol.py" \
  --brute "python3 brute.py" \
  --runs 500
```

If a mismatch is found, the exact failing input, expected output, and actual output are printed and written to `failing_case.txt`.
