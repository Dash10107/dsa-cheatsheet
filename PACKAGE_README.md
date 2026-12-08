# dsa-templates

A command-line tool for data structure and algorithm templates in Python, C++ and Java. It can install the templates as VS Code snippets, copy any template to your clipboard, and create and run contest folders for Codeforces, LeetCode, CSES and AtCoder practice.

[![PyPI](https://img.shields.io/pypi/v/dsa-templates?label=PyPI)](https://pypi.org/project/dsa-templates/)
[![npm](https://img.shields.io/npm/v/dsa-templates?label=npm)](https://www.npmjs.com/package/dsa-templates)
[![CI](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Dash10107/dsa-cheatsheet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/Dash10107/dsa-cheatsheet/blob/main/LICENSE)

The templates come from [dsa-cheatsheet](https://github.com/Dash10107/dsa-cheatsheet), where every C++ and Java file is compiled in CI and the data structures are tested against brute-force versions. The Python and Node.js versions of the CLI share the same templates and commands.

**Documentation:** https://dash10107.github.io/dsa-cheatsheet/
**Source code:** https://github.com/Dash10107/dsa-cheatsheet

## Installation

With Python 3.10 or newer:

```bash
pip install dsa-templates
```

With Node.js 18 or newer:

```bash
npm install -g dsa-templates
```

You can also run it once without installing, using `npx dsa-templates <command>` or `uvx dsa-templates <command>`. Both install methods provide the commands `dsa` and `dsa-templates`.

## Quick start

Install the snippets into your editor:

```bash
dsa setup
```

This finds VS Code, VS Code Insiders, Cursor and Windsurf on macOS, Linux and Windows, and adds the snippet files to each one. If it finds no editor, it writes them to `.vscode/` in the current folder instead (use `--editor` to choose). In a Python or C++ file, type a trigger and press `Tab`:

```text
cpq       → contest starter with fast input, cursor inside solve()
dsu       → disjoint set union (union-find)
seg       → segment tree, with a lazy propagation version
sl        → sorted list for Python, ordered multiset for C++
```

Java has a smaller set of snippets (`dsu`, `dp`, `bs`, `sw` and others); the [Templates](#templates) table shows which languages each trigger supports.

Create a folder for a contest. You get one file per problem and an `input.txt`:

```bash
dsa new round-1 A B C D --lang py   # or --lang cpp, --lang java
```

Paste the sample input into `round-1/input.txt` and, if you like, the sample output into `round-1/expected.txt`. Then run:

```console
$ dsa run round-1/A.py
[PASS] A.py < input.txt matched expected.txt (25.7 ms)
3
7
```

C++ files are compiled with `-std=c++20 -O2 -Wall -Wextra -DLOCAL`, and Java files with `javac`. Runs stop after 5 seconds by default; you can change this with `--timeout`.

To grab a single template without the snippets:

```bash
dsa search median               # find a template by keyword
dsa get fenwick --lang cpp --copy  # copy it to the clipboard
dsa get lca --lang py -o lca.py    # or save it to a file
```

For Python and C++, `dsa get` removes the template's built-in test code by default, so the output is ready to paste into a solution; add `--full` to keep it. Java templates are printed whole, including their example `main` method.

## Commands

| Command | Description |
| :--- | :--- |
| `dsa setup` | Install snippets into the editors it finds. `--editor` picks one editor, and `--editor local` writes to the current project's `.vscode/`. `--lang` installs a single language, and `--prefix-only` turns off the short triggers. |
| `dsa new <folder> [problems...]` | Create a contest folder (problems `A B C D` by default). Options: `--lang py\|cpp\|java`, `--fast` for the bulk-input Python starter, `--stress` to add the stress tester, `--force` to overwrite. |
| `dsa run <file>` | Compile if needed, run on `input.txt`, show the time taken, and compare with `expected.txt`. Options: `--in`, `--expected`, `--timeout`, and `--pypy` to run Python files with PyPy. |
| `dsa list [category]` | List all templates. Category is `starter`, `data-structure`, `algorithm` or `math`. |
| `dsa search <keywords>` | Search templates by name or tag, for example `xor`, `lca` or `median`. |
| `dsa get <name>` | Print a template. Options: `--lang`, `--copy`, `-o <file>`, `--full`. |
| `dsa snippets install\|uninstall\|path` | Install or remove snippet files, or show where they are installed. |
| `dsa stress` | Compare your solution with a brute-force solution on random tests from a generator, and report the first input where they differ. |
| `dsa doctor` | Check for `python3`, `pypy3`, `g++`, `javac`, `node`, your editors and installed snippets. |

An example stress test:

```bash
dsa stress --gen "python3 gen.py" --sol "./sol" --brute "python3 brute.py" --runs 500
```

## Templates

Run `dsa list` to see all 30 templates. Each one can be inserted with a `dsa-` trigger (such as `dsa-seg`) or a short trigger (such as `seg`).

| Short trigger | Template | Languages |
| :--- | :--- | :--- |
| `cp`, `cpq` | Contest starters with fast input (full and minimal) | Python, C++ |
| `sl` | Sorted list (pure Python, no `sortedcontainers`) / ordered multiset (C++ PBDS) | Python, C++ |
| `compress` | Coordinate compression | Python, C++ |
| `fact`, `nt` | Factorials and nCr modulo a prime, sieve, number theory | Python, C++ |
| `dsu`, `wdsu` | Disjoint set union; weighted and rollback DSU | Python, C++, Java (`dsu`) |
| `trie` | Prefix trie and binary XOR trie | Python, C++ |
| `sparse` | Sparse table for O(1) range min/max/GCD queries | Python, C++ |
| `bit` | Fenwick tree, including range-update and XOR versions | Python, C++ |
| `seg` | Segment tree and lazy segment tree | Python, C++ |
| `dijkstra` | Dijkstra, 0-1 BFS, Bellman-Ford, Floyd-Warshall, topological sort, MST, SCC, bridges | Python, C++ |
| `lca` | LCA with binary lifting, Euler tour, tree diameter, rerooting DP | Python, C++ |
| `kmp` | KMP, Z-function, rolling hash, Manacher's algorithm | Python, C++ |
| `mo` | Sqrt decomposition and Mo's algorithm | Python, C++ |
| `dinic` | Dinic's max flow / min cut and 2-SAT | Python, C++ |
| `dp`, `dpadv` | Core DP, LIS, knapsack variants, bitmask and digit DP | Python, C++, Java (`dp`) |
| `bs`, `bsans` | Binary search and binary search on the answer | Python, C++, Java (`bs`) |
| `sw`, `tp`, `pref` | Sliding window, two pointers, prefix sums | Python, C++, Java |
| `mstack`, `mqueue` | Monotonic stack and monotonic queue | Python, C++, Java |
| `dfsbfs`, `bt`, `heap` | DFS/BFS, backtracking, heaps | Python, C++, Java |

The full list of triggers is in the [snippet reference](https://dash10107.github.io/dsa-cheatsheet/snippets-reference/). For explanations, complexity tables and practice problems for each topic, see the [documentation site](https://dash10107.github.io/dsa-cheatsheet/).

## What it changes on your machine

- `dsa setup` and `dsa snippets install` add three files, named `dsa-cheatsheet-python.code-snippets`, `dsa-cheatsheet-cpp.code-snippets` and `dsa-cheatsheet-java.code-snippets`, to your editor's user snippets folder (or to `./.vscode/` if no editor is found), replacing earlier copies of those three files. Your other snippet files are never touched, so keep your own snippets in a differently named file.
- `dsa snippets uninstall` deletes only those three files.
- `dsa new` and `dsa get -o` write only to the paths you give them. `dsa new` does not overwrite existing files unless you pass `--force`.
- `dsa run` compiles into a temporary folder and deletes it afterwards.
- When `dsa stress` finds a mismatch, it saves the failing input to `failing_case.txt` in the current folder (overwriting any file with that name); use `--save <path>` to choose another file.
- The CLI has no third-party dependencies and makes no network requests.

## Requirements

- Python 3.10 or newer for the PyPI package, or Node.js 18 or newer for the npm package.
- `g++` or `clang++` to run C++ solutions, and a JDK (`javac`) to run Java solutions, if you use those languages. `dsa stress` also needs `python3`.
- Clipboard support uses `pbcopy` on macOS, `clip` on Windows, and `wl-copy`, `xclip` or `xsel` on Linux.

## Contributing

Bug reports with a failing input, Java ports of advanced templates, and new tests are all welcome. See the [contributing guide](https://github.com/Dash10107/dsa-cheatsheet/blob/main/CONTRIBUTING.md) and the [open issues](https://github.com/Dash10107/dsa-cheatsheet/issues).

## License

MIT. You can use the templates in contest submissions, projects and courses. Most judges allow code that was public before the contest started, but check the rules of each contest you enter.
