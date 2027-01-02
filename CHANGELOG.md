# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Java TreeMap-backed `OrderedMultiset` for duplicate-aware add/remove/count and nearest-key queries, with randomized differential tests (#100).
- ASCII diagrams in the heap, binary-tree and BST READMEs: array index mapping with sift-up, the four traversal orders, and BST insert and delete (#358).
- Quick-reference table of 25 interview patterns with template links, snippet prefixes and time complexities in `roadmaps/pattern-recognition.md` (#223).
- C++ STL custom comparator and GNU PBDS ordered-set cheatsheet (`cp-kit/cheatsheets/cpp-stl-comparators-and-pbds.md`, #300).
- `dsa diff <template> <file>` compares a clean template to local code in the Python and Node.js CLIs (#353).
- ASCII diagrams in the disjoint-set, sparse-table and linked-list READMEs: union by size and path compression, overlapping power-of-two query intervals, and pointer rewiring (#359).
- Common traversal pitfalls in `algorithms/dfs-bfs/README.md` (#91).
- `dsa run --eps <tol>` compares numeric output tokens with an absolute and relative tolerance in both the Python and Node.js CLIs (#355).
- Java FastScanner starter (`cp-kit/templates/StarterFastIO.java`) with buffered input and common helpers (#16).
- Common Pitfalls & Edge Cases section in `data-structures/disjoint-set/README.md`.
- Add `dsa stats` command with `--json` support.

### Fixed
- `MedianFinder.findMedian` in `data-structures/heap/Template.java` returns the right median when the sum of the two middle values does not fit in an `int`.
- Fix incorrect results in the Java prefix-sum template's `productExceptSelf` method and add automated regression tests (#341).

## [0.2.0] - 2026-12-22

### Added
- **New Data Structures & Algorithms:**
  - Heavy-Light Decomposition (HLD) in Python & C++20 (#239, @YJuDeAd).
  - Li Chao Tree (Convex Hull Trick) in Python & C++20 (#233, @YJuDeAd).
  - Aho-Corasick multi-pattern string matcher in Python, C++20 (#266, @YJuDeAd), and Java (#318, @Survivor1007).
  - Java Graph Algorithms suite (`algorithms/graphs/Template.java`, #312, @ghaniaparsa).
  - Java Prefix Trie & Binary XOR Trie (`data-structures/trie/Template.java`, #276, @MaxonT).
  - Java Weighted/Rollback DSU & Dual-Heap Sliding Window Median/MEX (#273, @Rohit-tanger).
- **Major CLI Upgrades (Python & Node.js Parity):**
  - `dsa run --all` numbered sample-case runner (#327) and `--timeout` with standardized `[TLE]` output (#309) (@YJuDeAd).
  - `dsa info <template>` (#238), `dsa open <template>` (#267), `dsa list --json` & `dsa search --json` (#234), `dsa new --expected` (#272), `dsa random` (#316), cross-platform `dsa get --copy` (#315), and `dsa completion bash` / `zsh` / `fish` (#310) (@YJuDeAd).
- **Cheatsheets, Roadmaps & Diagrams:**
  - 30-Day Coding Interview Study Plan (`roadmaps/30-day-interview-plan.md`, #313, @RathiNeha24).
  - Constraints-to-Time-Complexity (#270) & Modular Arithmetic and Integer Overflow (#271) cheatsheets (@MuhammadArsalanSiddique), plus Debugging & Stress-Testing Guide (#241, @Survivor1007).
  - Visual ASCII diagrams for Segment Tree, Fenwick Tree, and Trie READMEs (#307, @VaibhavRajDwivedi).
  - Common Pitfalls sections across `prefix-sum`, `monotonic-stack`, `binary-search`, `stack`, `dp`, `utils`, `queue`, and `strings` (#232, #236, #259, #260, #261, #262, #263, #265).
- **Verification & Test Coverage:**
  - Library Checker `static_range_sum` C++ benchmark (#240, @harshita168y).
  - Comprehensive unit & parity tests across CLI, snippets, catalog, strings, sliding-window, monotonic-stack, prefix-sum, C++ two-pointers/monotonic-queue, and Java binary-search (#229–#231, #235, #237, #258, #264, #268, #274, #275, #311).

### Fixed
- Return zero platforms for an empty schedule in the Python greedy template's `minimum_platforms` (#317, @swayamn72).
- Handle zero rows or columns in the Python, C++ and Java 2D prefix-sum templates and reject queries on empty matrices (#308, @rajvveer).
- Reject zero divisors in the prefix-sum subarray counters, and expose the same count in Python (#257, @ImagineNotChetng).
- Use 64-bit prefix sums and result counts in the C++ and Java divisible-subarray counters (#269, @Survivor1007).
- Fix int overflow in the Java binary search template's median, k-th smallest (an infinite loop) and k closest methods, reject the median of two empty arrays, and add always-on edge-case checks (#275, @Stephen-Agyemang).
- Report the command and case on stress tester timeouts and save the input when the solution times out (#255, @VENKATESH7569).
- Return zero for non-positive window sizes in the Python sliding window template and cover all four helpers with boundary tests (#235, @VENKATESH7569).
- Fix unsigned underflow in the C++ threeSum template for inputs with fewer than three elements (#264, @Ishan1412).
- Fix incorrect next greater element results in the C++ monotonic queue template (#274, @Ishan1412).

## [0.1.5] - 2026-12-13

### Added
- Interactive VS Code Command Palette action **`DSA: Search & Insert Template`** (`vscode-extension/extension.js`) to fuzzy-search all 73 Python, C++20, and Java templates with active-language prioritization and snippet tab-stop insertion (#128, #226).
- Unit and randomized differential tests for every function in `algorithms/binary-search/template.py` (#207, @pkray2012), `data-structures/linked-list/template.py` (#205, @YJuDeAd), `data-structures/hashmap/template.py` (#206, @YJuDeAd), and `data-structures/disjoint-set/template.py` (#209, @veeda241).
- Common pitfalls sections for `algorithms/monotonic-stack/README.md` and `algorithms/monotonic-queue/README.md` (#208, @8Ashwinee).
- Upgraded contributor bots (`PR Title Lint`, `Welcome Contributors`, `PR Coordinator & CI Helper`, and `/help` in `/take`) removing `pull_request_target` startup failures and adding automated `build_registry.py` CI hints (#210), plus Node 24-native GitHub Actions (#226).

### Fixed
- Edge cases in `algorithms/binary-search/template.py`: `find_peak_element([])` returns `-1` instead of index `0`, `find_minimum_rotated([])` and `sqrt_binary_search` on a negative number raise `ValueError`, and docstrings clarify preconditions (#207, @pkray2012).
- Explicit `strict=False` on `zip(...)` in `data-structures/disjoint-set/template.py` (#209, @veeda241).

## [0.1.4] - 2026-12-12

### Added
- Competitive Companion listener (`dsa listen` in Python and Node CLIs) to auto-import problems and sample test cases directly from Codeforces, AtCoder, CSES, and LeetCode (#182, @YJuDeAd).
- Comprehensive unit & randomized test suites for `arrays/implementation.py` (#181), `dp/framework.py` (#180), `utils/*` (#179), `divide-and-conquer` (#183), `bst` (#184), `dp` (#185), `dfs-bfs` (#186), `queue` (#189), and `monotonic-queue` (#190) (@YJuDeAd).
- Java edge-case self-tests for `data-structures/binary-tree/Template.java` (#188, @jay23606).
- Time & space complexity tables in `algorithms/dfs-bfs/README.md` and `algorithms/dp/README.md` (#178, @flaviomartil), plus Common Pitfalls & Edge Cases in `algorithms/backtracking/README.md` (#187, @8Ashwinee).

### Fixed
- Boundary and edge-case bugs uncovered by the new test suites in `data-structures/arrays/implementation.py`, `algorithms/dp/framework.py`, `algorithms/dfs-bfs/template.py`, `data-structures/queue/template.py`, `algorithms/monotonic-queue/template.py`, and `utils/*.py` (#179–#190, @YJuDeAd).

## [0.1.3] - 2026-12-11

### Added
- Interactive beginner setup wizard `dsa init` (Python and Node CLIs) to configure default language, VS Code snippets, and a practice workspace in one step (#140, @etolip).
- Comprehensive unit tests for Python stack (#102, @Weverton-Correia), binary tree (#104, @TheNinoDev), backtracking (#105, @loveyadav8478-blip), and greedy (#141, @8Ashwinee) templates.
- Common pitfalls and edge-cases guide for `algorithms/greedy/README.md` (#103, @8Ashwinee).
- Index READMEs for `data-structures/` and `algorithms/`, per-topic CLI/VS Code tips across handbook pages, live download badges, Contributors grid, and stale-claim auto-unassign automation (#106, #126).

### Changed
- `dsa run --pypy` (Python and Node CLIs) runs `.py` files with `pypy3`; when `pypy3` is not installed it now prints an install hint before falling back to CPython, instead of falling back silently (#142, @pkray2012).

### Fixed
- Implemented the stubbed `next_greater_element` in `data-structures/stack/template.py` using a monotonic stack and added unit tests in `tests/test_stack.py` (#101, @fkalsasx).
- Replaced legacy `actions/first-interaction@v1` in `Welcome Contributors` with SHA-pinned `actions/github-script@v9` (#125).

## [0.1.2] - 2026-12-08

### Added
- Automated first-come-first-served issue assignment (`/take`, `/unassign`) and duplicate PR heads-up workflows (#70).
- Zero-dependency PyPI, npm, VS Code Marketplace, and GitHub stats script (`make stats`) plus weekly Actions summary dashboard (#71).
- Randomized unit tests for the Python two-pointers (#64) and heap (#68) templates.

### Changed
- Improved VS Code Marketplace searchability and listing polish (`DSA Templates` display name, `python` & `cheatsheet` keywords, dark indigo gallery banner, animated demo preview, and 1-click Marketplace install links).

### Fixed
- Python Dinic max flow template: `_dfs_push` is now iterative, so long augmenting paths no longer raise `RecursionError` (#67, #69).
- Implemented the stubbed `merge_sorted_arrays`, `top_k_frequent`, `kth_smallest_in_matrix` and `sliding_window_maximum` in `data-structures/heap/template.py` (they returned `None`), and added `tests/test_heap.py` covering every heap template function (#68).

## [0.1.1] - 2026-12-08

### Added
- VS Code extension (`vscode-extension/`) that installs the snippets from the Visual Studio Marketplace or Open VSX, plus a workflow that packages it on PRs and publishes it on release.
- README and docs artwork, an illustrative CLI demo, and a packaged extension icon.
- Google Search Console verification file, preserved with the images during documentation builds.
- Library Checker verification of nine C++ templates in CI (`verify/`, #66).
- A meta description for every documentation page (#62).
- Contributor guide sections and a dev container (#60).

### Changed
- Switched Visual Studio Marketplace publishing to OIDC Trusted Publishing, with setup instructions in `MAINTAINERS.md`.
- Rewrote the GitHub README and the PyPI/npm package README in plainer language, with a table of contents, a real `dsa run` example, and a section on using the templates (license, contest rules, and exactly which files the CLI writes).
- Updated the package description, keywords and project links on PyPI and npm.
- Toned down headings and the meta description on the documentation site.

### Fixed
- C++ `tarjanScc` and `TwoSAT::solve` used a recursive DFS that overflowed the stack on deep graphs; both are now iterative (#65).
- `docs/cli.md`: the `dsa stress` example used a non-existent `-n` flag (use `--runs`) and unquoted commands, and the `dsa list` example used a non-existent `--category` flag.

## [0.1.0] - 2026-12-08

### Added
- **Zero-Dependency Python & npm CLI + VS Code Snippet Installer:** `dsa_cli/` (`pyproject.toml`) and `bin/dsa.mjs` (`package.json`) powered by single-source `registry.json` and `snippets/dsa-cheatsheet-{python,cpp,java}.code-snippets` (`dsa setup`, `dsa new`, `dsa list`, `dsa search`, `dsa get --copy`, `dsa snippets`, `dsa stress`, `dsa doctor`), plus `.github/workflows/publish.yml` for PyPI & npm releases.
- **Beginner Contest Essentials:** Pure-Python sqrt-bucketed `SortedList` + C++20 `OrderedMultiset` (`data-structures/sorted-list/`), `CoordinateCompressor` (`utils/coord_compress.{py,cpp}`), and `cp-kit/cheatsheets/cpp-pitfalls-and-memory.md`.
- **Open-Source Governance & Automation:** `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `MAINTAINERS.md`, `ROADMAP.md`, `CHANGELOG.md`, `CITATION.cff`, `THIRD_PARTY_NOTICES.md`, `.editorconfig`, `.gitattributes`, `.gitignore`, `.pre-commit-config.yaml`, `ruff.toml`, `Makefile`, issue/PR templates, `CODEOWNERS`, Dependabot, and GitHub Actions (`ci.yml`, `codeql.yml`, `scorecard.yml`, `pr-title-lint.yml`, `stale.yml`, `greetings.yml`, `labels.yml`, `docs.yml`).
- **Searchable Docs Site:** Auto-generated MkDocs Material handbook (`mkdocs.yml`, `docs/index.md`, `scripts/prepare_docs.py`) published via GitHub Pages.
- **CP Battle Kit (`cp-kit/`):** Python/PyPy fast I/O starter (`safe_key`, `@bootstrap`), C++20 starter (`splitmix64`, guarded PBDS), differential `stress_test.py`, Python-in-CP speed guide, and bitmask tricks cheatsheet.
- **Advanced Data Structures (Python + C++20):** `trie/` (Prefix + Binary XOR Trie), `sparse-table/` ($O(1)$ RMQ/GCD), `fenwick-tree/` (`FenwickTree`, Dual-BIT `RangeFenwick`, `XorFenwick`), `segment-tree/` (non-commutative `IterativeSegmentTree`, `LazySegmentTree`), plus `WeightedDSU` & `RollbackDSU`.
- **Advanced Algorithms (Python + C++20):** `graphs/` (Dijkstra, 0-1 BFS, Bellman-Ford negative cycle, Floyd-Warshall, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges), `trees/` (Transposed Binary Lifting LCA, Euler Tour, Diameter, Rerooting DP, Small-to-Large Merging), `string-algorithms/` (KMP, Z-Algorithm, Anti-Hack Double Rolling Hash, Manacher), `sqrt-decomposition/` (Block Decomp, Step-Size Bucketing, Serpentine Mo's), `flow-and-2sat/` (Dinic's Max Flow/Min Cut, 2-SAT), expanded `dp/` & `binary-search/`, and Dual-Heap Sliding Window Median/Cost/Mex.
- **Math & Geometry (`utils/`):** `number_theory.py` (`SieveSPF`, `ModComb`, non-coprime `crt_general`), `matrix_expo.py`, `geometry.py` (exact-integer intersections & Convex Hull), and C++20 `math_kit.cpp`.
- **Study Roadmaps (`roadmaps/`):** Pattern Recognition Matrix, Curated Interview Ladder (Easy → Hard), and CP/CSES Progression Guide (CF 800 → 2000+).
- **Automated Verification (`tests/`, `scripts/`):** Multi-language template verification (`verify_templates.py`), Markdown link checker (`check_links.py`), and randomized differential `pytest` suite.

### Fixed
- Resolved all C++20 (Clang & strict Ubuntu GCC) and Java 21 compilation failures across existing templates, and added missing `algorithms/sliding-window/Template.java`.
- Optimized `DisjointSet::getSize()` in C++ from $O(n)$ to $O(\alpha(n))$ using union-by-size.
- Fixed `ZeroDivisionError` in `utils/array_utils.py` on empty arrays.
- Fixed all 9 broken `./patterns/*` links in root `README.md` and added `patterns/README.md` redirect pointer.

[Unreleased]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.5...v0.2.0
[0.1.5]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/Dash10107/dsa-cheatsheet/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Dash10107/dsa-cheatsheet/releases/tag/v0.1.0
