#!/usr/bin/env python3
"""
Generate `registry.json` and VS Code `.code-snippets` files directly from the
repository's verified templates (single source of truth for both Python & npm CLIs).

Usage:
    python3 scripts/build_registry.py          # Generate registry.json and snippets/
    python3 scripts/build_registry.py --check  # Verify generated files are up to date (CI)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

# Curated catalog linking each template ID to its prefixes, tags, and verified source files.
CATALOG: list[dict[str, Any]] = [
    {
        "id": "cp-starter",
        "name": "Competitive Programming Fast I/O Starter",
        "category": "starter",
        "prefix": "dsa-cp",
        "short_prefix": "cp",
        "tags": ["contest", "codeforces", "fastio", "starter", "template", "pbds"],
        "description": "Contest fast I/O starter (Python anti-hack + @bootstrap / C++20 splitmix64 + PBDS)",
        "files": {
            "py": "cp-kit/templates/starter_fast_io.py",
            "cpp": "cp-kit/templates/starter_cpp20.cpp",
        },
        "keep_main": True,
    },
    {
        "id": "sorted-list",
        "name": "SortedList / OrderedMultiset",
        "category": "data-structure",
        "prefix": "dsa-sl",
        "short_prefix": "sl",
        "tags": ["sortedlist", "multiset", "pbds", "order-statistic", "bisect", "kth"],
        "description": "Pure-Python sqrt-bucketed SortedList (for Codeforces), C++20 OrderedMultiset & Java TreeMap multiset",
        "files": {
            "py": "data-structures/sorted-list/template.py",
            "cpp": "data-structures/sorted-list/template.cpp",
            "java": "data-structures/sorted-list/Template.java",
        },
    },
    {
        "id": "coord-compress",
        "name": "Coordinate Compression",
        "category": "math",
        "prefix": "dsa-compress",
        "short_prefix": "compress",
        "tags": ["coordinate", "compression", "rank", "bisect", "offline"],
        "description": "Map arbitrary values (+/-10^18) into dense 0..U-1 ranks for BIT/SegTree",
        "files": {
            "py": "utils/coord_compress.py",
            "cpp": "utils/coord_compress.cpp",
        },
    },
    {
        "id": "dsu",
        "name": "Disjoint Set Union (DSU)",
        "category": "data-structure",
        "prefix": "dsa-dsu",
        "short_prefix": "dsu",
        "tags": ["union-find", "connectivity", "components", "kruskal"],
        "description": "Union-Find with path compression & O(1) component size",
        "files": {
            "py": "data-structures/disjoint-set/template.py",
            "cpp": "data-structures/disjoint-set/template.cpp",
            "java": "data-structures/disjoint-set/Template.java",
        },
    },
    {
        "id": "dsu-advanced",
        "name": "Weighted & Rollback DSU",
        "category": "data-structure",
        "prefix": "dsa-dsu-adv",
        "short_prefix": "wdsu",
        "tags": ["weighted-dsu", "potential", "parity", "rollback", "dynamic-connectivity"],
        "description": "Weighted (Potential) DSU for difference/parity checks + undoable RollbackDSU",
        "files": {
            "py": "data-structures/disjoint-set/advanced_dsu.py",
            "cpp": "data-structures/disjoint-set/advanced_dsu.cpp",
        },
    },
    {
        "id": "trie",
        "name": "Prefix Trie & Binary XOR Trie",
        "category": "data-structure",
        "prefix": "dsa-trie",
        "short_prefix": "trie",
        "tags": ["prefix-tree", "xor", "bitwise", "max-xor", "lazy-delete"],
        "description": "Multiplicity Prefix Trie + Binary XOR Trie with lazy deletion",
        "files": {
            "py": "data-structures/trie/template.py",
            "cpp": "data-structures/trie/template.cpp",
            "java": "data-structures/trie/Template.java",
        },
    },
    {
        "id": "sparse-table",
        "name": "Sparse Table (O(1) RMQ/GCD)",
        "category": "data-structure",
        "prefix": "dsa-sparse",
        "short_prefix": "sparse",
        "tags": ["rmq", "gcd", "range-min", "range-max", "static", "idempotent"],
        "description": "O(1) static range min/max/gcd/AND/OR with transposed cache-friendly layout",
        "files": {
            "py": "data-structures/sparse-table/template.py",
            "cpp": "data-structures/sparse-table/template.cpp",
        },
    },
    {
        "id": "fenwick",
        "name": "Fenwick Tree (BIT & RangeFenwick)",
        "category": "data-structure",
        "prefix": "dsa-bit",
        "short_prefix": "bit",
        "tags": ["fenwick", "bit", "range-sum", "range-add", "xor", "kth", "inversions"],
        "description": "0-indexed FenwickTree (O(n) build + lower_bound), Dual-BIT RangeFenwick & XorFenwick",
        "files": {
            "py": "data-structures/fenwick-tree/template.py",
            "cpp": "data-structures/fenwick-tree/template.cpp",
        },
    },
    {
        "id": "segtree",
        "name": "Segment Tree (Iterative Monoid & Lazy)",
        "category": "data-structure",
        "prefix": "dsa-seg",
        "short_prefix": "seg",
        "tags": ["segment-tree", "lazy", "range-assign", "range-add", "monoid", "rmq"],
        "description": "Bottom-up non-commutative IterativeSegmentTree + range_add/range_assign LazySegmentTree",
        "files": {
            "py": "data-structures/segment-tree/template.py",
            "cpp": "data-structures/segment-tree/template.cpp",
        },
    },
    {
        "id": "li-chao-tree",
        "name": "Li Chao Tree (Dynamic CHT)",
        "category": "data-structure",
        "prefix": "dsa-lichao",
        "short_prefix": "lichao",
        "tags": [
            "li-chao",
            "convex-hull-trick",
            "cht",
            "lines",
            "dp-optimization",
            "sparse-segment-tree",
        ],
        "description": "Dynamic sparse Li Chao Tree for online min/max linear function queries in O(log X)",
        "files": {
            "py": "data-structures/li-chao-tree/template.py",
            "cpp": "data-structures/li-chao-tree/template.cpp",
        },
    },
    {
        "id": "hld",
        "name": "Heavy-Light Decomposition (HLD)",
        "category": "data-structure",
        "prefix": "dsa-hld",
        "short_prefix": "hld",
        "tags": [
            "hld",
            "heavy-light-decomposition",
            "tree",
            "lca",
            "path-queries",
            "subtree",
        ],
        "description": "100% iterative Heavy-Light Decomposition with LCA, path_ranges, and subtree_range",
        "files": {
            "py": "data-structures/heavy-light-decomposition/template.py",
            "cpp": "data-structures/heavy-light-decomposition/template.cpp",
        },
    },
    {
        "id": "graphs",
        "name": "Graph Algorithms (Dijkstra, 0-1 BFS, Bellman-Ford, Floyd-Warshall, MST, SCC, Bridges)",
        "category": "algorithm",
        "prefix": "dsa-graph",
        "short_prefix": "dijkstra",
        "tags": ["dijkstra", "bfs", "bellman-ford", "negative-cycle", "floyd", "floyd-warshall", "topo", "mst", "kruskal", "scc", "tarjan", "bridges"],
        "description": "Dijkstra, 0-1 BFS, Bellman-Ford negative cycle, Floyd-Warshall, Kahn Topo, Kruskal MST, Tarjan SCC & Bridges",
        "files": {
            "py": "algorithms/graphs/template.py",
            "cpp": "algorithms/graphs/template.cpp",
            "java": "algorithms/graphs/Template.java",
        },
    },
    {
        "id": "trees",
        "name": "Tree Algorithms (Binary Lifting LCA, Euler Tour, Rerooting, Small-to-Large)",
        "category": "algorithm",
        "prefix": "dsa-lca",
        "short_prefix": "lca",
        "tags": ["lca", "binary-lifting", "euler-tour", "diameter", "rerooting", "small-to-large", "dsu-on-tree"],
        "description": "100% iterative Transposed Binary Lifting LCA, Euler Tour, Diameter, Rerooting DP, Small-to-Large",
        "files": {
            "py": "algorithms/trees/template.py",
            "cpp": "algorithms/trees/template.cpp",
        },
    },
    {
        "id": "strings",
        "name": "String Algorithms (KMP, Z-Func, Double Rolling Hash, Manacher)",
        "category": "algorithm",
        "prefix": "dsa-kmp",
        "short_prefix": "kmp",
        "tags": ["kmp", "z-algorithm", "rolling-hash", "anti-hack", "manacher", "palindrome"],
        "description": "KMP prefix function, Z-Algorithm, Anti-Hack Double Rolling Hash, and Manacher's O(N) palindromes",
        "files": {
            "py": "algorithms/string-algorithms/template.py",
            "cpp": "algorithms/string-algorithms/template.cpp",
        },
    },
    {
        "id": "sqrt",
        "name": "Sqrt Decomposition, Step-Size Bucketing & Mo's Algorithm",
        "category": "algorithm",
        "prefix": "dsa-mo",
        "short_prefix": "mo",
        "tags": ["sqrt", "mo", "bucketing", "offline", "distinct", "strided"],
        "description": "SqrtBlockArray, Step-Size Bucketing (LC 3655), and Serpentine Mo's Algorithm",
        "files": {
            "py": "algorithms/sqrt-decomposition/template.py",
            "cpp": "algorithms/sqrt-decomposition/template.cpp",
        },
    },
    {
        "id": "flow-2sat",
        "name": "Dinic's Max Flow / Min Cut & 2-SAT",
        "category": "algorithm",
        "prefix": "dsa-dinic",
        "short_prefix": "dinic",
        "tags": ["flow", "max-flow", "min-cut", "bipartite-matching", "2sat", "sat"],
        "description": "Dinic's Max Flow & Min Cut (current-arc opt) + Iterative-SCC 2-SAT solver",
        "files": {
            "py": "algorithms/flow-and-2sat/template.py",
            "cpp": "algorithms/flow-and-2sat/template.cpp",
        },
    },
    {
        "id": "dp-advanced",
        "name": "Advanced DP (LIS, Knapsack, Bitmask, Digit, Interval)",
        "category": "algorithm",
        "prefix": "dsa-dp-adv",
        "short_prefix": "dpadv",
        "tags": ["lis", "knapsack", "bitmask", "tsp", "digit-dp", "interval-dp"],
        "description": "O(N log N) LIS reconstruction, 0/1/Unbounded/Bounded Knapsack, Bitmask, Digit & Interval DP",
        "files": {
            "py": "algorithms/dp/advanced_dp.py",
            "cpp": "algorithms/dp/advanced_dp.cpp",
        },
    },
    {
        "id": "bs-advanced",
        "name": "Binary Search on Answer, Real BS & Ternary Search",
        "category": "algorithm",
        "prefix": "dsa-bs-ans",
        "short_prefix": "bsans",
        "tags": ["binary-search", "predicate", "first-true", "last-true", "float", "ternary"],
        "description": "first_true/last_true BS on answer, fixed-iteration Real BS, and Ternary Search",
        "files": {
            "py": "algorithms/binary-search/advanced_bs.py",
            "cpp": "algorithms/binary-search/advanced_bs.cpp",
        },
    },
    {
        "id": "window-median",
        "name": "Sliding Window Median, L1 Cost & MEX",
        "category": "algorithm",
        "prefix": "dsa-win-med",
        "short_prefix": "winmed",
        "tags": ["sliding-window", "median", "cost", "mex", "dual-heap"],
        "description": "O(N log K) Dual-Heap Sliding Window Median & L1 Cost + Sliding Window MEX",
        "files": {
            "py": "algorithms/sliding-window/advanced_window.py",
            "cpp": "algorithms/sliding-window/advanced_window.cpp",
        },
    },
    {
        "id": "number-theory",
        "name": "Number Theory (Linear Sieve/SPF, ModComb, CRT)",
        "category": "math",
        "prefix": "dsa-math",
        "short_prefix": "nt",
        "tags": ["sieve", "spf", "primes", "ncr", "modcomb", "factorial", "crt", "gcd"],
        "description": "Linear Sieve + SPF factorization, O(1) ModComb (nCr/Catalan), and non-coprime CRT",
        "files": {
            "py": "utils/number_theory.py",
            "cpp": "utils/math_kit.cpp",
        },
    },
    {
        "id": "matrix-expo",
        "name": "Matrix Exponentiation & Linear Recurrence",
        "category": "math",
        "prefix": "dsa-matpow",
        "short_prefix": "matpow",
        "tags": ["matrix", "exponentiation", "fibonacci", "recurrence"],
        "description": "O(K^3 log N) modular matrix multiplication, matrix power & linear recurrence",
        "files": {
            "py": "utils/matrix_expo.py",
        },
    },
    {
        "id": "geometry",
        "name": "2D Geometry & Convex Hull",
        "category": "math",
        "prefix": "dsa-geo",
        "short_prefix": "geo",
        "tags": ["geometry", "cross", "convex-hull", "intersection", "polygon"],
        "description": "Exact-integer 2D cross/dot/orient, segment intersection, Shoelace area & Convex Hull",
        "files": {
            "py": "utils/geometry.py",
        },
    },
    {
        "id": "sliding-window",
        "name": "Sliding Window Core Patterns",
        "category": "algorithm",
        "prefix": "dsa-sw",
        "short_prefix": "sw",
        "tags": ["sliding-window", "subarray", "substring"],
        "description": "Fixed-size & variable-size sliding window templates",
        "files": {
            "py": "algorithms/sliding-window/template.py",
            "cpp": "algorithms/sliding-window/template.cpp",
            "java": "algorithms/sliding-window/Template.java",
        },
    },
    {
        "id": "two-pointers",
        "name": "Two Pointers",
        "category": "algorithm",
        "prefix": "dsa-tp",
        "short_prefix": "tp",
        "tags": ["two-pointers", "sorted", "pairs"],
        "description": "Opposite-ends & same-direction two pointers templates",
        "files": {
            "py": "algorithms/two-pointers/template.py",
            "cpp": "algorithms/two-pointers/template.cpp",
            "java": "algorithms/two-pointers/Template.java",
        },
    },
    {
        "id": "binary-search",
        "name": "Binary Search Core",
        "category": "algorithm",
        "prefix": "dsa-bs",
        "short_prefix": "bs",
        "tags": ["binary-search", "lower-bound", "upper-bound"],
        "description": "Standard binary search, first/last occurrence, and rotated array search",
        "files": {
            "py": "algorithms/binary-search/template.py",
            "cpp": "algorithms/binary-search/template.cpp",
            "java": "algorithms/binary-search/Template.java",
        },
    },
    {
        "id": "prefix-sum",
        "name": "Prefix Sum (1D & 2D)",
        "category": "algorithm",
        "prefix": "dsa-pref",
        "short_prefix": "pref",
        "tags": ["prefix-sum", "2d-prefix", "subarray-sum"],
        "description": "1D/2D prefix sums and subarray-sum-equals-K templates",
        "files": {
            "py": "algorithms/prefix-sum/template.py",
            "cpp": "algorithms/prefix-sum/template.cpp",
            "java": "algorithms/prefix-sum/Template.java",
        },
    },
    {
        "id": "monotonic-stack",
        "name": "Monotonic Stack",
        "category": "algorithm",
        "prefix": "dsa-mstack",
        "short_prefix": "mstack",
        "tags": ["monotonic-stack", "nge", "histogram"],
        "description": "Next greater/smaller element & histogram area templates",
        "files": {
            "py": "algorithms/monotonic-stack/template.py",
            "cpp": "algorithms/monotonic-stack/template.cpp",
            "java": "algorithms/monotonic-stack/Template.java",
        },
    },
    {
        "id": "monotonic-queue",
        "name": "Monotonic Queue (Deque)",
        "category": "algorithm",
        "prefix": "dsa-mqueue",
        "short_prefix": "mqueue",
        "tags": ["monotonic-queue", "deque", "sliding-max"],
        "description": "Monotonic deque for O(N) sliding window min/max",
        "files": {
            "py": "algorithms/monotonic-queue/template.py",
            "cpp": "algorithms/monotonic-queue/template.cpp",
            "java": "algorithms/monotonic-queue/Template.java",
        },
    },
    {
        "id": "dfs-bfs",
        "name": "DFS & BFS Traversals",
        "category": "algorithm",
        "prefix": "dsa-dfsbfs",
        "short_prefix": "dfsbfs",
        "tags": ["dfs", "bfs", "graph", "grid", "traversal"],
        "description": "Graph and grid DFS/BFS traversal templates",
        "files": {
            "py": "algorithms/dfs-bfs/template.py",
            "cpp": "algorithms/dfs-bfs/template.cpp",
            "java": "algorithms/dfs-bfs/Template.java",
        },
    },
    {
        "id": "dp",
        "name": "Dynamic Programming Core",
        "category": "algorithm",
        "prefix": "dsa-dp",
        "short_prefix": "dp",
        "tags": ["dp", "memoization", "tabulation", "lcs", "edit-distance"],
        "description": "Core 1D/2D dynamic programming templates",
        "files": {
            "py": "algorithms/dp/template.py",
            "cpp": "algorithms/dp/template.cpp",
            "java": "algorithms/dp/Template.java",
        },
    },
    {
        "id": "backtracking",
        "name": "Backtracking Core",
        "category": "algorithm",
        "prefix": "dsa-bt",
        "short_prefix": "bt",
        "tags": ["backtracking", "permutations", "subsets", "n-queens"],
        "description": "Permutations, combinations, subsets, and constraint-search templates",
        "files": {
            "py": "algorithms/backtracking/template.py",
            "cpp": "algorithms/backtracking/template.cpp",
            "java": "algorithms/backtracking/Template.java",
        },
    },
    {
        "id": "heap",
        "name": "Heap / Priority Queue",
        "category": "data-structure",
        "prefix": "dsa-heap",
        "short_prefix": "heap",
        "tags": ["heap", "priority-queue", "top-k"],
        "description": "Min/max heap and top-K priority queue templates",
        "files": {
            "py": "data-structures/heap/template.py",
            "cpp": "data-structures/heap/template.cpp",
            "java": "data-structures/heap/Template.java",
        },
    },
]

# Hand-crafted ultra-ergonomic beginner starter snippets with VS Code $0 cursor stops.
HANDCRAFTED_SNIPPETS: dict[str, dict[str, dict[str, Any]]] = {
    "py": {
        "CP Quick Starter (Codeforces Python)": {
            "scope": "python",
            "prefix": ["dsa-cp-quick", "cpq"],
            "body": [
                "import sys",
                "input = sys.stdin.readline",
                "",
                "",
                "def solve() -> None:",
                "    ${0:n = int(input())}",
                "",
                "",
                "def main() -> None:",
                "    t = int(input())",
                "    for _ in range(t):",
                "        solve()",
                "",
                "",
                'if __name__ == "__main__":',
                "    main()",
            ],
            "description": "Minimal Codeforces Python multi-test fast I/O starter (cursor lands in solve)",
        },
        "Modular Factorial + InvFact (Python)": {
            "scope": "python",
            "prefix": ["dsa-fact", "fact"],
            "body": [
                "MOD = ${1:10**9 + 7}",
                "MAXN = ${2:200_005}",
                "fact = [1] * (MAXN + 1)",
                "for i in range(1, MAXN + 1):",
                "    fact[i] = fact[i - 1] * i % MOD",
                "inv_fact = [1] * (MAXN + 1)",
                "inv_fact[MAXN] = pow(fact[MAXN], MOD - 2, MOD)",
                "for i in range(MAXN, 0, -1):",
                "    inv_fact[i - 1] = inv_fact[i] * i % MOD",
                "",
                "def nCr(n: int, r: int) -> int:",
                "    if r < 0 or r > n:",
                "        return 0",
                "    return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD",
                "$0",
            ],
            "description": "Precompute modular factorials, inverse factorials, and O(1) nCr",
        },
    },
    "cpp": {
        "CP Quick Starter (C++20)": {
            "scope": "cpp",
            "prefix": ["dsa-cp-quick", "cpq"],
            "body": [
                "#include <bits/stdc++.h>",
                "using namespace std;",
                "",
                "using ll = long long;",
                "",
                "void solve() {",
                "    ${0:int n; cin >> n;}",
                "}",
                "",
                "int main() {",
                "    ios::sync_with_stdio(false);",
                "    cin.tie(nullptr);",
                "    int t = 1;",
                "    cin >> t;",
                "    while (t--) solve();",
                "    return 0;",
                "}",
            ],
            "description": "Minimal C++20 Codeforces starter with fast I/O (cursor lands in solve)",
        },
        "Modular Factorial + InvFact (C++20)": {
            "scope": "cpp",
            "prefix": ["dsa-fact", "fact"],
            "body": [
                "constexpr long long MOD = ${1:1'000'000'007LL};",
                "auto modPow = [](long long a, long long e) {",
                "    long long r = 1; a %= MOD;",
                "    for (; e > 0; e >>= 1, a = a * a % MOD) if (e & 1) r = r * a % MOD;",
                "    return r;",
                "};",
                "int MAXN = ${2:200005};",
                "vector<long long> fact(MAXN + 1, 1), invFact(MAXN + 1, 1);",
                "for (int i = 1; i <= MAXN; ++i) fact[i] = fact[i - 1] * i % MOD;",
                "invFact[MAXN] = modPow(fact[MAXN], MOD - 2);",
                "for (int i = MAXN; i >= 1; --i) invFact[i - 1] = invFact[i] * i % MOD;",
                "auto nCr = [&](int n, int r) -> long long {",
                "    if (r < 0 || r > n) return 0;",
                "    return fact[n] * invFact[r] % MOD * invFact[n - r] % MOD;",
                "};",
                "$0",
            ],
            "description": "Precompute modular factorials, inverse factorials, and O(1) nCr in C++20",
        },
    },
    "java": {},
}

VSCODE_SCOPE = {
    "py": ("python", "dsa-cheatsheet-python.code-snippets"),
    "cpp": ("cpp", "dsa-cheatsheet-cpp.code-snippets"),
    "java": ("java", "dsa-cheatsheet-java.code-snippets"),
}


def strip_smoke_main(code: str, lang: str, keep_main: bool = False) -> str:
    """Strip standalone smoke-test main blocks so VS Code snippets paste clean reusable code."""
    text = code.replace("\r\n", "\n").strip()
    if keep_main:
        return text

    if lang == "py":
        idx = text.find('\nif __name__ == "__main__":')
        if idx == -1:
            idx = text.find("\nif __name__ == '__main__':")
        if idx != -1:
            text = text[:idx].rstrip()
    elif lang == "cpp":
        match = re.search(r"\nint\s+main\s*\([^)]*\)\s*\{", text)
        if match:
            text = text[: match.start()].rstrip()
    elif lang == "java":
        start = text.find("\n    // BEGIN TEMPLATE SMOKE TESTS")
        end = text.find("\n    // END TEMPLATE SMOKE TESTS", start)
        if start != -1 and end != -1:
            marker_end = end + len("\n    // END TEMPLATE SMOKE TESTS")
            text = (text[:start] + text[marker_end:]).rstrip()
    return text


def escape_vscode_snippet_line(line: str) -> str:
    """Escape literal `$` and `\\` characters for VS Code snippet bodies."""
    return line.replace("\\", "\\\\").replace("$", "\\$")


def build_artifacts() -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    entries: list[dict[str, Any]] = []
    snippet_files: dict[str, dict[str, Any]] = {
        filename: {} for _, filename in VSCODE_SCOPE.values()
    }

    # Seed hand-crafted ergonomic snippets first
    for lang, custom_map in HANDCRAFTED_SNIPPETS.items():
        _, filename = VSCODE_SCOPE[lang]
        snippet_files[filename].update(custom_map)

    for item in CATALOG:
        files: dict[str, str] = {}
        for lang, rel_path in item["files"].items():
            full = ROOT / rel_path
            if not full.exists():
                raise FileNotFoundError(f"Catalog entry '{item['id']}' missing file: {rel_path}")
            files[lang] = rel_path

            scope, filename = VSCODE_SCOPE[lang]
            raw = full.read_text(encoding="utf-8", errors="replace")
            cleaned = strip_smoke_main(raw, lang, keep_main=bool(item.get("keep_main", False)))
            body = [escape_vscode_snippet_line(line) for line in cleaned.splitlines()]
            body.append("$0")

            prefixes = [item["prefix"]]
            if item.get("short_prefix"):
                prefixes.append(item["short_prefix"])

            snippet_files[filename][item["name"]] = {
                "scope": scope,
                "prefix": prefixes,
                "body": body,
                "description": item["description"],
            }

        entries.append(
            {
                "id": item["id"],
                "name": item["name"],
                "category": item["category"],
                "prefix": item["prefix"],
                "short_prefix": item.get("short_prefix", ""),
                "tags": item["tags"],
                "description": item["description"],
                "files": files,
            }
        )

    registry = {
        "schema_version": 1,
        "repository": "https://github.com/Dash10107/dsa-cheatsheet",
        "templates": entries,
    }
    return registry, snippet_files


def build_snippets_reference_md(registry: dict[str, Any]) -> str:
    """Render a searchable Markdown reference of all VS Code triggers & CLI templates."""
    lines: list[str] = [
        "# VS Code Snippets & Template Reference",
        "",
        "> Auto-generated from `registry.json` and `snippets/` by `scripts/build_registry.py`.",
        "> Install all snippets in one command with `dsa setup` (or `dsa setup --prefix-only` for `dsa-*` triggers only).",
        "",
        "## Quick Ergonomic Contest Snippets",
        "",
        "Hand-crafted snippets with interactive cursor tab-stops (`$1`, `$0`) for fast contest typing:",
        "",
        "| Language | Snippet | Triggers (`Tab`) | Description |",
        "| :--- | :--- | :--- | :--- |",
    ]
    lang_labels = {"py": "Python", "cpp": "C++20", "java": "Java"}
    for lang, custom_map in HANDCRAFTED_SNIPPETS.items():
        for name, spec in custom_map.items():
            prefixes = spec["prefix"] if isinstance(spec["prefix"], list) else [spec["prefix"]]
            trig = ", ".join(f"`{p}`" for p in prefixes)
            desc = str(spec.get("description", "")).replace("|", "\\|")
            lines.append(f"| {lang_labels.get(lang, lang)} | {name} | {trig} | {desc} |")

    lines.extend(
        [
            "",
            "## Full Template Catalog (CLI + Snippets)",
            "",
            "Use any **Template ID** with `dsa get <id> --lang <py|cpp|java> --copy`, or type its **VS Code Trigger** + `Tab`:",
            "",
            "| Template ID | VS Code Triggers | Languages | Category | Description |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for item in registry["templates"]:
        triggers = [f"`{item['prefix']}`"]
        if item.get("short_prefix"):
            triggers.append(f"`{item['short_prefix']}`")
        langs = ", ".join(sorted(item["files"].keys()))
        desc = str(item["description"]).replace("|", "\\|")
        lines.append(
            f"| `{item['id']}` | {' / '.join(triggers)} | `{langs}` | `{item['category']}` | {desc} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build registry.json and VS Code snippet files.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if registry.json or snippets/ are out of sync.",
    )
    args = parser.parse_args()

    registry, snippet_files = build_artifacts()
    targets: dict[Path, str] = {
        ROOT / "registry.json": json.dumps(registry, indent=2, ensure_ascii=False) + "\n",
        ROOT / "docs" / "snippets-reference.md": build_snippets_reference_md(registry),
    }
    for filename, data in snippet_files.items():
        targets[ROOT / "snippets" / filename] = json.dumps(data, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        stale: list[str] = []
        for path, expected in targets.items():
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            print(
                "Generated registry/snippets out of sync. Run `python3 scripts/build_registry.py`:\n  - "
                + "\n  - ".join(stale),
                file=sys.stderr,
            )
            return 1
        print(f"[registry] {len(targets)} generated files are up to date.")
        return 0

    for path, content in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"[registry] wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
