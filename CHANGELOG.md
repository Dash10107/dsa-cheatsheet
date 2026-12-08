# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
- Implemented the stubbed `merge_sorted_arrays`, `top_k_frequent`, `kth_smallest_in_matrix` and `sliding_window_maximum` in `data-structures/heap/template.py` (they returned `None`), and added `tests/test_heap.py` covering every heap template function.
- Resolved all C++20 (Clang & strict Ubuntu GCC) and Java 21 compilation failures across existing templates, and added missing `algorithms/sliding-window/Template.java`.
- Optimized `DisjointSet::getSize()` in C++ from $O(n)$ to $O(\alpha(n))$ using union-by-size.
- Fixed `ZeroDivisionError` in `utils/array_utils.py` on empty arrays.
- Fixed all 9 broken `./patterns/*` links in root `README.md` and added `patterns/README.md` redirect pointer.
