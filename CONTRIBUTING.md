# Contributing to `dsa-cheatsheet`

Thanks for your interest in contributing! Whether you are fixing an edge-case bug in a template,
porting a Python/C++ template to Java, improving a complexity table, or adding a curated problem
ladder, every well-tested contribution is welcome.

By participating in this repository you agree to follow our [Code of Conduct](./CODE_OF_CONDUCT.md).

## Ways to Contribute

- **Fix a bug or edge case** in an existing template (off-by-one, integer overflow, missing header, wrong complexity).
- **Port a template to Java** — new competitive programming modules ship in **Python** and **C++20** first, and Java ports are tracked as `good first issue` tickets.
- **Add a new data structure, algorithm, or CP technique** that is genuinely reusable in interviews or contests (open a *Template / topic request* issue first so we avoid duplicates).
- **Improve explanations & curated problem ladders** — clearer recognition signals, pitfalls, or Easy → Medium → Hard / CSES / Codeforces links.
- **Add tests** — randomized stress tests against brute-force reference implementations are especially valuable.

> **Anti-bloat rule:** This repository is a curated, copy-paste-ready reference—not a raw dump of
> hundreds of problem solutions. Every file must be reusable, self-contained, and verified.

## Local Setup & Verification

Requirements (depending on which languages you touch):

- **Python ≥ 3.10** (`ruff`, `pytest`)
- **C++20 compiler** (`g++` or `clang++`)
- **JDK 17+** (`javac`, `java`)

Use the `Makefile` shortcuts to check everything locally before opening a pull request:

```bash
make check          # Run all checks (Python, C++, Java, Markdown links)
make test           # Run pytest unit & stress tests
make verify-cpp     # Compile all C++ templates with -std=c++20 -Wall -Wextra
make verify-java    # Compile all Java templates with javac
make verify-links   # Verify all internal Markdown links resolve
```

## Template Quality Contract

Every topic folder under `data-structures/<topic>/` or `algorithms/<topic>/` should follow this structure:

```text
<category>/<topic>/
├── README.md        # When to use, complexity table, pitfalls, curated problem ladder
├── template.py      # Clean, copy-paste-ready Python 3 implementation
├── template.cpp     # Clean, copy-paste-ready C++20 implementation (compiles with -Wall -Wextra)
└── Template.java    # Clean Java implementation (optional for brand-new CP modules; tracked via issue)
```

### Checklist for Every Topic `README.md`
1. **When to Use (Recognition Signals):** Concrete constraint ranges and problem clues (e.g., `$N \le 2 \cdot 10^5$, point update + range sum -> Fenwick Tree`).
2. **Complexity Cheat Table:** Exact time and space complexity per operation.
3. **Common Pitfalls & Edge Cases:** Real bugs people hit (0- vs 1-indexing, overflow, hash hacks, recursion depth, empty inputs).
4. **Curated Problem Ladder:** High-signal Easy → Medium → Hard LeetCode and/or CSES / Codeforces practice problems.

### Checklist for Code Templates
- **Copy-paste ready:** Self-contained, clean API, zero pseudo-code placeholders.
- **Compiler-clean:** No syntax errors, no missing includes/imports, no shadowed stdlib collisions.
- **Verified:** Include unit tests (and randomized brute-force comparison for advanced data structures like Segment Trees, Fenwick Trees, or Sparse Tables) under `tests/`.

## Pull Request Workflow

1. **Open or claim an issue** first for new topics or larger refactors. Typo or single-bug fixes can go straight to a PR.
2. **Branch from `main`** using `<type>/<short-description>` (e.g., `feat/fenwick-tree`, `fix/dsu-size-o1`, `docs/sliding-window-pitfalls`).
3. **Keep PRs focused:** One topic, fix, or improvement per pull request makes review fast and git history clean.
4. **Use [Conventional Commits](https://www.conventionalcommits.org/):**
   - `feat(ds): add dual-BIT RangeFenwick template`
   - `fix(cpp): resolve missing headers in backtracking template`
   - `docs(readme): fix broken links to algorithms directory`
   - `test(ds): add randomized stress tests for segment tree`
   - `chore(oss): ...`, `ci: ...`, `refactor: ...`
5. **Preserve existing URLs:** Never rename or delete existing `data-structures/*`, `algorithms/*`, or `utils/*` folders without maintainer approval—external links and search engines point directly to them.
6. **Fill out the PR template** and link any related issue (`Fixes #123`). Update `[Unreleased]` in [`CHANGELOG.md`](./CHANGELOG.md) for user-visible changes.
7. Pull requests are **squash-merged** once CI passes and a maintainer approves (see [`MAINTAINERS.md`](./MAINTAINERS.md)).
