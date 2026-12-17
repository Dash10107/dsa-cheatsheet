"""Unit and randomized differential tests for Heavy-Light Decomposition (Python and C++20)."""

from __future__ import annotations

import random
import shutil
import subprocess
from pathlib import Path

import pytest

from tests._loader import load_module

ROOT = Path(__file__).resolve().parent.parent
hld_mod = load_module("data-structures/heavy-light-decomposition/template.py")


class _BIT:
    """Minimal 0-indexed Fenwick Tree for differential HLD tests."""

    def __init__(self, arr: list[int]) -> None:
        self.n = len(arr)
        self.tree = [0] * (self.n + 1)
        for i, v in enumerate(arr):
            self.add(i, v)

    def add(self, idx: int, delta: int) -> None:
        i = idx + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix_sum(self, idx: int) -> int:
        s = 0
        i = idx + 1
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def range_sum(self, l: int, r: int) -> int:
        return self.prefix_sum(r) - (self.prefix_sum(l - 1) if l > 0 else 0)


class _MaxSegTree:
    """Minimal iterative 0-indexed max Segment Tree for differential HLD tests."""

    def __init__(self, arr: list[int]) -> None:
        self.n = len(arr)
        self.tree = [-(10**18)] * (2 * self.n)
        for i, v in enumerate(arr):
            self.tree[self.n + i] = v
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])

    def set_val(self, idx: int, val: int) -> None:
        i = idx + self.n
        self.tree[i] = val
        i >>= 1
        while i:
            self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])
            i >>= 1

    def range_max(self, l: int, r: int) -> int:
        res = -(10**18)
        l += self.n
        r += self.n + 1
        while l < r:
            if l & 1:
                res = max(res, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                res = max(res, self.tree[r])
            l >>= 1
            r >>= 1
        return res


def _build_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def _naive_parent_depth(n: int, adj: list[list[int]], root: int) -> tuple[list[int], list[int]]:
    parent = [-1] * n
    depth = [0] * n
    queue = [root]
    visited = [False] * n
    visited[root] = True
    for u in queue:
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                parent[v] = u
                depth[v] = depth[u] + 1
                queue.append(v)
    return parent, depth


def _naive_path_nodes(u: int, v: int, parent: list[int], depth: list[int]) -> tuple[int, list[int]]:
    nodes: list[int] = []
    while u != v:
        if depth[u] < depth[v]:
            u, v = v, u
        nodes.append(u)
        u = parent[u]
    nodes.append(u)
    return u, nodes


def test_hld_edge_cases_and_guards() -> None:
    # Invalid constructions
    with pytest.raises(ValueError):
        hld_mod.HLD(0, [])
    with pytest.raises(ValueError):
        hld_mod.HLD(2, [[], []], root=2)
    with pytest.raises(ValueError):
        hld_mod.HLD(2, [[]])
    with pytest.raises(ValueError):
        hld_mod.HLD(3, [[1], [0], []])  # disconnected

    # Single node (N = 1)
    hld1 = hld_mod.HLD(1, [[]], root=0)
    assert hld1.lca(0, 0) == 0
    assert hld1.path_ranges(0, 0) == [(0, 0)]
    assert hld1.path_ranges(0, 0, is_edge=True) == []
    assert hld1.subtree_range(0) == (0, 0)

    with pytest.raises(ValueError):
        hld1.lca(0, 1)
    with pytest.raises(ValueError):
        hld1.path_ranges(-1, 0)
    with pytest.raises(ValueError):
        hld1.subtree_range(1)

    # Star graph centered at 0 (N = 7)
    star_adj = _build_adj(7, [(0, i) for i in range(1, 7)])
    hld_star = hld_mod.HLD(7, star_adj, root=0)
    assert hld_star.lca(2, 5) == 0
    assert hld_star.lca(0, 4) == 0
    assert hld_star.lca(3, 3) == 3
    assert hld_star.subtree_range(0) == (0, 6)
    for leaf in range(1, 7):
        sl, sr = hld_star.subtree_range(leaf)
        assert sl == sr == hld_star.pos[leaf]
        assert hld_star.path_ranges(leaf, leaf, is_edge=True) == []
        assert hld_star.path_ranges(leaf, leaf) == [(hld_star.pos[leaf], hld_star.pos[leaf])]


def test_hld_line_graph_iterative_no_recursion() -> None:
    # Degenerate path of 5,000 nodes (far above Python's default recursion limit of 1000)
    n = 5000
    adj: list[list[int]] = [[] for _ in range(n)]
    for i in range(n - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)

    hld = hld_mod.HLD(n, adj, root=0)
    assert hld.lca(0, n - 1) == 0
    assert hld.lca(1234, 4321) == 1234
    assert len(hld.path_ranges(0, n - 1)) == 1
    assert hld.path_ranges(0, n - 1) == [(0, n - 1)]
    assert hld.subtree_range(0) == (0, n - 1)
    assert hld.subtree_range(n - 1) == (n - 1, n - 1)


def test_hld_pasted_after_import_sys_has_no_future_syntax_error() -> None:
    src = (ROOT / "data-structures" / "heavy-light-decomposition" / "template.py").read_text(
        encoding="utf-8"
    )
    body = src.split('if __name__ == "__main__":', 1)[0]
    pasted = "import sys\n\n" + body
    ns: dict[str, object] = {}
    exec(compile(pasted, "<pasted-hld>", "exec"), ns)
    hld = ns["HLD"](3, [[1], [0, 2], [1]], 0)  # type: ignore[operator]
    assert hld.lca(1, 2) == 1  # type: ignore[attr-defined]


@pytest.mark.parametrize("seed", [101, 202, 303])
def test_hld_randomized_differential_vertex_and_edge(seed: int) -> None:
    rng = random.Random(seed)
    for _trial in range(15):
        n = rng.randint(2, 60)
        edges = [(rng.randint(0, v - 1), v) for v in range(1, n)]
        adj = _build_adj(n, edges)
        root = rng.randint(0, n - 1)
        hld = hld_mod.HLD(n, adj, root=root)
        bf_parent, bf_depth = _naive_parent_depth(n, adj, root)

        vals = [rng.randint(-1000, 1000) for _ in range(n)]
        base = [0] * n
        for u in range(n):
            base[hld.pos[u]] = vals[u]

        bit = _BIT(base)
        seg = _MaxSegTree(base)

        for _step in range(80):
            op = rng.randint(0, 3)
            if op == 0:
                # Point update
                u = rng.randint(0, n - 1)
                nv = rng.randint(-1000, 1000)
                delta = nv - vals[u]
                vals[u] = nv
                bit.add(hld.pos[u], delta)
                seg.set_val(hld.pos[u], nv)
            elif op == 1:
                # Vertex path sum + path max + LCA
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                bf_lca, path_nodes = _naive_path_nodes(u, v, bf_parent, bf_depth)
                assert hld.lca(u, v) == bf_lca

                bf_sum = sum(vals[x] for x in path_nodes)
                bf_max = max(vals[x] for x in path_nodes)
                hld_sum = 0
                hld_max = -(10**18)
                for l, r in hld.path_ranges(u, v, is_edge=False):
                    hld_sum += bit.range_sum(l, r)
                    hld_max = max(hld_max, seg.range_max(l, r))
                assert hld_sum == bf_sum
                assert hld_max == bf_max
            elif op == 2:
                # Edge-mode path sum + path max (excludes LCA)
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                bf_lca, path_nodes = _naive_path_nodes(u, v, bf_parent, bf_depth)
                edge_nodes = [x for x in path_nodes if x != bf_lca]
                bf_sum = sum(vals[x] for x in edge_nodes)
                bf_max = max((vals[x] for x in edge_nodes), default=-(10**18))
                hld_sum = 0
                hld_max = -(10**18)
                for l, r in hld.path_ranges(u, v, is_edge=True):
                    hld_sum += bit.range_sum(l, r)
                    hld_max = max(hld_max, seg.range_max(l, r))
                assert hld_sum == bf_sum
                assert hld_max == bf_max
            else:
                # Subtree sum
                u = rng.randint(0, n - 1)
                sl, sr = hld.subtree_range(u)
                hld_sub = bit.range_sum(sl, sr)
                bf_sub = 0
                for x in range(n):
                    cur = x
                    while cur != -1 and cur != u:
                        cur = bf_parent[cur]
                    if cur == u:
                        bf_sub += vals[x]
                assert hld_sub == bf_sub


def test_hld_cpp20_differential(tmp_path: Path) -> None:
    if shutil.which("g++") is None:
        pytest.skip("g++ not installed")

    cpp_path = ROOT / "data-structures" / "heavy-light-decomposition" / "template.cpp"
    cpp_src = cpp_path.read_text(encoding="utf-8")
    body = cpp_src.split("int main()", 1)[0]

    driver = (
        body
        + """
struct BIT {
    int n;
    vector<long long> t;
    BIT(int n_) : n(n_), t(n_ + 1, 0) {}
    void add(int idx, long long d) {
        for (int i = idx + 1; i <= n; i += i & -i) t[i] += d;
    }
    long long pref(int idx) const {
        long long s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += t[i];
        return s;
    }
    long long query(int l, int r) const {
        return pref(r) - (l > 0 ? pref(l - 1) : 0);
    }
};

struct MaxSeg {
    int n;
    vector<long long> t;
    MaxSeg(int n_) : n(n_), t(2 * n_, numeric_limits<long long>::min()) {}
    void set_val(int idx, long long v) {
        int i = idx + n;
        t[i] = v;
        for (i >>= 1; i > 0; i >>= 1) t[i] = max(t[2 * i], t[2 * i + 1]);
    }
    long long query(int l, int r) const {
        long long res = numeric_limits<long long>::min();
        for (l += n, r += n + 1; l < r; l >>= 1, r >>= 1) {
            if (l & 1) res = max(res, t[l++]);
            if (r & 1) res = max(res, t[--r]);
        }
        return res;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, root;
    if (!(cin >> n >> root)) return 0;
    vector<vector<int>> adj(n);
    for (int i = 0; i < n - 1; ++i) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    HLD hld(n, adj, root);
    BIT bit(n);
    MaxSeg seg(n);
    for (int i = 0; i < n; ++i) {
        long long val;
        cin >> val;
        bit.add(hld.pos[i], val);
        seg.set_val(hld.pos[i], val);
    }
    int q;
    cin >> q;
    while (q--) {
        int type;
        cin >> type;
        if (type == 0) {
            int u;
            long long delta, new_val;
            cin >> u >> delta >> new_val;
            bit.add(hld.pos[u], delta);
            seg.set_val(hld.pos[u], new_val);
        } else if (type == 1) {
            int u, v;
            cin >> u >> v;
            long long psum = 0;
            long long pmax = numeric_limits<long long>::min();
            for (auto [l, r] : hld.path_ranges(u, v, false)) {
                psum += bit.query(l, r);
                pmax = max(pmax, seg.query(l, r));
            }
            cout << hld.lca(u, v) << ' ' << psum << ' ' << pmax << '\\n';
        } else {
            int u;
            cin >> u;
            auto [l, r] = hld.subtree_range(u);
            cout << bit.query(l, r) << '\\n';
        }
    }
    return 0;
}
"""
    )
    src_file = tmp_path / "hld_diff.cpp"
    bin_file = tmp_path / "hld_diff"
    src_file.write_text(driver, encoding="utf-8")

    compile_res = subprocess.run(
        [
            "g++",
            "-std=c++20",
            "-O2",
            "-Wall",
            "-Wextra",
            "-Werror",
            str(src_file),
            "-o",
            str(bin_file),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert compile_res.returncode == 0, compile_res.stderr

    rng = random.Random(2026)
    n = 80
    edges = [(rng.randint(0, v - 1), v) for v in range(1, n)]
    adj = _build_adj(n, edges)
    root = rng.randint(0, n - 1)
    bf_parent, bf_depth = _naive_parent_depth(n, adj, root)
    vals = [rng.randint(-1000, 1000) for _ in range(n)]

    lines_in = [f"{n} {root}"]
    lines_in.extend(f"{u} {v}" for u, v in edges)
    lines_in.append(" ".join(str(x) for x in vals))

    ops = 200
    lines_in.append(str(ops))
    expected: list[str] = []

    for _ in range(ops):
        t = rng.randint(0, 2)
        if t == 0:
            u = rng.randint(0, n - 1)
            nv = rng.randint(-1000, 1000)
            delta = nv - vals[u]
            vals[u] = nv
            lines_in.append(f"0 {u} {delta} {nv}")
        elif t == 1:
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            lines_in.append(f"1 {u} {v}")
            bf_lca, path_nodes = _naive_path_nodes(u, v, bf_parent, bf_depth)
            psum = sum(vals[x] for x in path_nodes)
            pmax = max(vals[x] for x in path_nodes)
            expected.append(f"{bf_lca} {psum} {pmax}")
        else:
            u = rng.randint(0, n - 1)
            lines_in.append(f"2 {u}")
            sub_sum = 0
            for x in range(n):
                cur = x
                while cur != -1 and cur != u:
                    cur = bf_parent[cur]
                if cur == u:
                    sub_sum += vals[x]
            expected.append(str(sub_sum))

    run_res = subprocess.run(
        [str(bin_file)],
        input="\n".join(lines_in) + "\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert run_res.stdout.strip().splitlines() == expected
