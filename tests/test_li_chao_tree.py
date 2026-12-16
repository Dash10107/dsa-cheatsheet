"""Unit and randomized differential tests for LiChaoTree (Python and C++20)."""

from __future__ import annotations

import random
import shutil
import subprocess
from pathlib import Path

import pytest

from tests._loader import load_module

ROOT = Path(__file__).resolve().parent.parent
lct_mod = load_module("data-structures/li-chao-tree/template.py")


def _brute_eval(lines: list[tuple[int, int]], x: int, minimize: bool) -> int:
    vals = (m * x + b for m, b in lines)
    return min(vals) if minimize else max(vals)


def test_li_chao_edge_cases_and_bounds() -> None:
    with pytest.raises(ValueError):
        lct_mod.LiChaoTree(10, 5)

    # Empty tree returns +INF (min) or -INF (max)
    t_min = lct_mod.LiChaoTree(-100, 100, minimize=True)
    t_max = lct_mod.LiChaoTree(-100, 100, minimize=False)
    assert t_min.query(0) == lct_mod.INF
    assert t_max.query(0) == -lct_mod.INF

    with pytest.raises(ValueError):
        t_min.query(-101)
    with pytest.raises(ValueError):
        t_min.query(101)

    # Single line and parallel / duplicate slopes
    t_min.add_line(3, 10)
    assert t_min.query(-100) == -290
    assert t_min.query(100) == 310

    t_min.add_line(3, 25)  # strictly worse parallel line
    assert t_min.query(0) == 10
    t_min.add_line(3, -5)  # strictly better parallel line
    assert t_min.query(-100) == -305
    assert t_min.query(0) == -5
    assert t_min.query(100) == 295

    # Single-point domain [x, x]
    t_pt = lct_mod.LiChaoTree(-7, -7, minimize=True)
    t_pt.add_line(2, 10)
    t_pt.add_line(-3, -30)
    assert t_pt.query(-7) == min(2 * (-7) + 10, -3 * (-7) - 30)


def test_li_chao_pasted_after_import_sys_has_no_future_syntax_error() -> None:
    src = (ROOT / "data-structures" / "li-chao-tree" / "template.py").read_text(encoding="utf-8")
    body = src.split('if __name__ == "__main__":', 1)[0]
    pasted = "import sys\n\n" + body
    ns: dict[str, object] = {}
    exec(compile(pasted, "<pasted-li-chao>", "exec"), ns)
    tree = ns["LiChaoTree"](-10, 10, minimize=True)  # type: ignore[operator]
    tree.add_line(2, 1)  # type: ignore[attr-defined]
    assert tree.query(3) == 7  # type: ignore[attr-defined]


def test_li_chao_python_allocation_failure_preserves_existing_optimum(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    tree = lct_mod.LiChaoTree(-2, 2, minimize=True)
    tree.add_line(1, 0)  # y = x

    orig_node = lct_mod._Node
    calls = 0

    def failing_node(m: int, b: int) -> object:
        nonlocal calls
        calls += 1
        raise MemoryError("simulated allocation failure")

    monkeypatch.setattr(lct_mod, "_Node", failing_node)
    with pytest.raises(MemoryError):
        tree.add_line(0, -1)  # wins at mid=0, displaces y=x, fails allocating left child
    monkeypatch.setattr(lct_mod, "_Node", orig_node)

    assert calls == 1
    assert tree.query(-2) == -2
    assert tree.query(0) == 0


@pytest.mark.parametrize("minimize", [True, False])
def test_li_chao_randomized_small_domain(minimize: bool) -> None:
    rng = random.Random(123 if minimize else 456)
    lo, hi = -60, 60
    tree = lct_mod.LiChaoTree(lo, hi, minimize=minimize)
    lines: list[tuple[int, int]] = []

    for step in range(400):
        if not lines or step % 3 != 0:
            m = rng.randint(-50, 50)
            b = rng.randint(-500, 500)
            tree.add_line(m, b)
            lines.append((m, b))
        else:
            x = rng.randint(lo, hi)
            assert tree.query(x) == _brute_eval(lines, x, minimize)

    for x in (lo, -1, 0, 1, hi):
        assert tree.query(x) == _brute_eval(lines, x, minimize)


@pytest.mark.parametrize("minimize", [True, False])
def test_li_chao_randomized_large_coordinates_and_values(minimize: bool) -> None:
    rng = random.Random(789 if minimize else 987)
    lo, hi = -(10**9), 10**9
    tree = lct_mod.LiChaoTree(lo, hi, minimize=minimize)
    lines: list[tuple[int, int]] = []

    for _step in range(500):
        if not lines or rng.random() < 0.45:
            m = rng.randint(-(10**9), 10**9)
            b = rng.randint(-(10**18), 10**18)
            tree.add_line(m, b)
            lines.append((m, b))
        else:
            x = rng.randint(lo, hi)
            assert tree.query(x) == _brute_eval(lines, x, minimize)


def test_li_chao_cpp20_differential(tmp_path: Path) -> None:
    if shutil.which("g++") is None:
        pytest.skip("g++ not installed")

    cpp_path = ROOT / "data-structures" / "li-chao-tree" / "template.cpp"
    cpp_src = cpp_path.read_text(encoding="utf-8")
    body = cpp_src.split("int main()", 1)[0]

    driver = (
        body
        + """
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int mode;
    long long lo, hi;
    if (!(cin >> mode >> lo >> hi)) return 0;
    LiChaoTree tree(lo, hi, mode == 0);
    int q;
    cin >> q;
    while (q--) {
        int op;
        cin >> op;
        if (op == 1) {
            long long m, b;
            cin >> m >> b;
            tree.add_line(m, b);
        } else {
            long long x;
            cin >> x;
            cout << tree.query(x) << '\\n';
        }
    }
    return 0;
}
"""
    )
    src_file = tmp_path / "lct_driver.cpp"
    bin_file = tmp_path / "lct_driver.exe"
    src_file.write_text(driver, encoding="utf-8")

    comp = subprocess.run(
        ["g++", "-std=c++20", "-O2", "-Wall", "-Wextra", str(src_file), "-o", str(bin_file)],
        capture_output=True,
        text=True,
    )
    if comp.returncode != 0 and "unrecognized command line option '-std=c++20'" in comp.stderr:
        pytest.skip("Installed g++ does not support -std=c++20")
    assert comp.returncode == 0, comp.stderr

    rng = random.Random(2026)
    for mode in (0, 1):
        minimize = mode == 0
        lo, hi = -(10**9), 10**9
        lines: list[tuple[int, int]] = []
        ops: list[str] = []
        expected: list[int] = []

        # Query empty tree first
        ops.append("2 0")
        expected.append(2**62 - 1)  # Placeholder checked separately below

        for _ in range(300):
            if not lines or rng.random() < 0.45:
                m = rng.randint(-(10**9), 10**9)
                b = rng.randint(-(10**18), 10**18)
                lines.append((m, b))
                ops.append(f"1 {m} {b}")
            else:
                x = rng.randint(lo, hi)
                ops.append(f"2 {x}")
                expected.append(_brute_eval(lines, x, minimize))

        stdin_data = f"{mode} {lo} {hi}\n{len(ops)}\n" + "\n".join(ops) + "\n"
        run = subprocess.run(
            [str(bin_file)],
            input=stdin_data,
            capture_output=True,
            text=True,
            check=True,
        )
        got = [int(line) for line in run.stdout.strip().splitlines()]
        assert len(got) == len(expected)
        # First query was on empty tree: +/- LiChaoTree::INF
        assert (got[0] > 10**18) if minimize else (got[0] < -(10**18))
        assert got[1:] == expected[1:]


def test_li_chao_cpp20_midpoint_and_overflow(tmp_path: Path) -> None:
    if shutil.which("g++") is None:
        pytest.skip("g++ not installed")

    cpp_path = ROOT / "data-structures" / "li-chao-tree" / "template.cpp"
    body = cpp_path.read_text(encoding="utf-8").split("int main()", 1)[0]
    driver = (
        body
        + """
int main() {
    LiChaoTree wide(-1LL, numeric_limits<long long>::max(), true);
    wide.add_line(0, 42);
    wide.add_line(-1, 10);
    assert(wide.query(-1) == 11);
    assert(wide.query(0) == 10);

    LiChaoTree neg(-3LL, -2LL, true);
    neg.add_line(1, 0);
    neg.add_line(-1, -5);
    assert(neg.query(-3) == -3);
    assert(neg.query(-2) == -3);

    LiChaoTree ovf;
    ovf.add_line(numeric_limits<long long>::max(), 1);
    bool threw = false;
    try {
        (void)ovf.query(1);
    } catch (const overflow_error&) {
        threw = true;
    }
    assert(threw);
    return 0;
}
"""
    )
    src_file = tmp_path / "lct_edge.cpp"
    bin_file = tmp_path / "lct_edge.exe"
    src_file.write_text(driver, encoding="utf-8")

    comp = subprocess.run(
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
    )
    if comp.returncode != 0 and "unrecognized command line option '-std=c++20'" in comp.stderr:
        pytest.skip("Installed g++ does not support -std=c++20")
    assert comp.returncode == 0, comp.stderr
    subprocess.run([str(bin_file)], check=True)
