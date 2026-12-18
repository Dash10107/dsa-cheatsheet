# Verification against Library Checker

Unit tests check templates against small brute-force versions. The programs in this folder go further: each one solves a problem from [Library Checker](https://judge.yosupo.jp) using one of our C++ templates, and runs it on that problem's official test data, including the large and adversarial cases.

Nothing is submitted to the judge. [`scripts/verify_judge.py`](../scripts/verify_judge.py) generates the tests locally from a pinned commit of [library-checker-problems](https://github.com/yosupo06/library-checker-problems), compiles the template (with its smoke-test `main` removed, exactly as `dsa get` gives it to you) together with the program here, runs every test, and grades the output with the problem's own checker. CI runs it on every change to a C++ template and once a week.

## What is verified

| Template | Library Checker problem | Tests |
| :--- | :--- | ---: |
| [Fenwick tree](../data-structures/fenwick-tree/template.cpp) | [point_add_range_sum](https://judge.yosupo.jp/problem/point_add_range_sum) | 21 |
| [Segment tree](../data-structures/segment-tree/template.cpp) (non-commutative monoid) | [point_set_range_composite](https://judge.yosupo.jp/problem/point_set_range_composite) | 16 |
| [Disjoint set union](../data-structures/disjoint-set/template.cpp) | [unionfind](https://judge.yosupo.jp/problem/unionfind) | 18 |
| [Sparse table](../data-structures/sparse-table/template.cpp) | [staticrmq](https://judge.yosupo.jp/problem/staticrmq) | 27 |
| [LCA (binary lifting)](../algorithms/trees/template.cpp) | [lca](https://judge.yosupo.jp/problem/lca) | 25 |
| [Z-function](../algorithms/string-algorithms/template.cpp) | [zalgorithm](https://judge.yosupo.jp/problem/zalgorithm) | 29 |
| [Dijkstra](../algorithms/graphs/template.cpp) | [shortest_path](https://judge.yosupo.jp/problem/shortest_path) | 29 |
| [Tarjan SCC](../algorithms/graphs/template.cpp) | [scc](https://judge.yosupo.jp/problem/scc) | 12 |
| [2-SAT](../algorithms/flow-and-2sat/template.cpp) | [two_sat](https://judge.yosupo.jp/problem/two_sat) | 18 |
| [Prefix sum (`long long`)](../algorithms/prefix-sum/template.cpp) | [static_range_sum](https://judge.yosupo.jp/problem/static_range_sum) | 11 |

## Running it locally

You need Python 3.10+, `g++` and `git`. The first run downloads the Library Checker repository into `.cache/` and generates the tests, which takes a few seconds per problem.

```bash
python3 -m pip install colorlog              # needed by the Library Checker generators
python3 scripts/verify_judge.py              # every problem
python3 scripts/verify_judge.py unionfind    # one problem
```

On Linux, run `ulimit -s unlimited` first; Library Checker runs solutions with an unlimited stack.

## Adding a verification

This is a good contribution if you know a template well. Pick a [Library Checker problem](https://judge.yosupo.jp) that a template solves, then create `verify/<problem>.test.cpp`:

```cpp
// problem: unionfind
// template: data-structures/disjoint-set/template.cpp
#include <cstdio>

int main() {
    // Read the input, use the template's API, print the answer.
}
```

- The two header lines are required: the problem name exactly as in its URL, and the template's path.
- Write only `main` and any small helpers. The template's code is placed above your file, so you can use its classes and functions directly. Don't copy template code into this file.
- Read the input format on the problem page carefully; most Library Checker ranges are half-open `[l, r)`, while our templates usually take inclusive `[l, r]`.
- Add a row to the table above, run `python3 scripts/verify_judge.py <problem>`, and open a PR.

If a template fails a test, that's a useful finding: open an issue with the test name and the output of the script.
