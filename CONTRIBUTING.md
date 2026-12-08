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

Have a question before you start? Ask in [Discussions](https://github.com/Dash10107/dsa-cheatsheet/discussions); no question is too basic.

## Your First Contribution

If you have never contributed to an open-source project before, this is the whole process.

1. **Pick and claim an issue.** Issues labelled [`good first issue`](https://github.com/Dash10107/dsa-cheatsheet/labels/good%20first%20issue) are small and say exactly which files to change. Comment **`/take`** (or ask to be assigned) on an unassigned issue — our bot automatically assigns it to the first person who asks so two people don't duplicate work. If you stop working on it, comment **`/unassign`** to free it up.
2. **Fork and clone.** Click **Fork** on GitHub, then:
   ```bash
   git clone https://github.com/<your-username>/dsa-cheatsheet.git
   cd dsa-cheatsheet
   git switch -c test/two-pointers   # name the branch after your change
   ```
   You can also click **Code → Codespaces → Create codespace** on GitHub to get a ready-made environment in the browser with Python, a C++ compiler and Java already installed.
3. **Make the change.** For example, for a "add tests" issue, create `tests/test_two_pointers.py`:
   ```python
   from tests._loader import load_module

   tp = load_module("algorithms/two-pointers/template.py")


   def test_two_sum_sorted() -> None:
       assert tp.two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]  # 0-based indices
   ```
   Read the template first to see exactly what each function returns (here, 0-based indices), then write the test around that.
4. **Run the checks for what you changed.** You only need the toolchain for the language you touched; CI checks the rest.
   ```bash
   python3 -m pytest -q tests/test_two_pointers.py   # Python tests
   make verify-cpp                                   # if you changed C++
   make verify-java                                  # if you changed Java
   make verify-links                                 # if you changed Markdown
   ```
5. **Commit and open a pull request.** Use a [Conventional Commit](https://www.conventionalcommits.org/) title such as `test(python): add tests for the two pointers template`, and write `Fixes #<issue number>` in the description. A maintainer will review it; if changes are requested, push more commits to the same branch.

## Local Setup & Verification

Requirements, depending on which languages you touch:

- **Python ≥ 3.10** (`pytest`; `ruff` for `make lint`)
- **C++20 compiler** (`g++` or `clang++`)
- **JDK 17+** (`javac`, `java`)

The repository includes a [dev container](./.devcontainer/devcontainer.json), so GitHub Codespaces or VS Code's *Dev Containers: Reopen in Container* gives you all three without installing anything locally.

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

## Adding a New Template

A new topic touches a few places, because the same code is shown on GitHub, on the docs site, in the CLI and in the editor snippets. Open a *Template / topic request* issue first so we can agree on scope.

1. **Create the topic folder** following the structure above, e.g. `data-structures/<topic>/` with `README.md`, `template.py` and `template.cpp` (and `Template.java` if you can).
   - Put a small smoke test at the end of each file: `if __name__ == "__main__":` in Python, `int main()` in C++. The CLI and snippets strip everything from that point on, so keep it last and keep the reusable code above it.
2. **Add tests** in `tests/test_<topic>.py`, loading the template with `tests._loader.load_module("data-structures/<topic>/template.py")`. For data structures, compare against a brute-force version on random inputs (see `tests/test_fenwick_tree.py`).
3. **Register it for the CLI and snippets** by adding an entry to `CATALOG` in [`scripts/build_registry.py`](./scripts/build_registry.py):
   ```python
   {
       "id": "my-topic",                # used by `dsa get my-topic`
       "name": "My Topic",
       "category": "data-structure",    # starter | data-structure | algorithm | math
       "prefix": "dsa-mytopic",         # long snippet trigger, must be unique
       "short_prefix": "mytopic",       # short trigger, must be unique
       "tags": ["keywords", "for", "dsa", "search"],
       "description": "One line shown in `dsa list`",
       "files": {"py": "data-structures/my-topic/template.py", "cpp": "data-structures/my-topic/template.cpp"},
   },
   ```
   Then regenerate the derived files and commit them together with your change:
   ```bash
   python3 scripts/build_registry.py   # rewrites registry.json, snippets/ and docs/snippets-reference.md
   ```
   CI runs `python3 scripts/build_registry.py --check` and fails if you forget this step.
4. **Link it from the root [`README.md`](./README.md)** in the matching table. The docs site picks up new topic folders automatically.
5. **Run `make check`** (or the subset for your languages) and open the PR.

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
