import itertools
import math
import random

from tests._loader import load_module

mod = load_module("algorithms/backtracking/template.py")


def _normalize_lists(seqs):
    """Sort each inner sequence and sort the outer list for order-insensitive comparison."""
    return sorted(tuple(seq) for seq in seqs)


def _brute_force_combination_sum(candidates, target):
    """Reference solver for combination sum with element reuse on non-negative inputs."""
    results = set()
    items = sorted(candidates)
    n = len(items)

    def dfs(start, current, remaining):
        if remaining == 0:
            results.add(tuple(current))
            return
        for idx in range(start, n):
            if items[idx] > remaining:
                break
            current.append(items[idx])
            dfs(idx, current, remaining - items[idx])
            current.pop()

    dfs(0, [], target)
    return sorted(results)


def _is_valid_n_queens(board, n):
    """Verify board dimensions and ensure no queens attack along rows, cols, or diagonals."""
    if not isinstance(board, list) or len(board) != n:
        return False
    cols = set()
    diags = set()
    anti_diags = set()

    for r, row in enumerate(board):
        if not isinstance(row, str) or len(row) != n:
            return False
        queen_cols = [c for c, ch in enumerate(row) if ch == "Q"]
        if len(queen_cols) != 1:
            return False
        c = queen_cols[0]
        if c in cols or (r - c) in diags or (r + c) in anti_diags:
            return False
        cols.add(c)
        diags.add(r - c)
        anti_diags.add(r + c)

    return True


def _is_valid_parentheses(s):
    balance = 0
    for ch in s:
        if ch == "(":
            balance += 1
        elif ch == ")":
            balance -= 1
            if balance < 0:
                return False
        else:
            return False
    return balance == 0


def _brute_force_parentheses(n):
    if n == 0:
        return [""]
    valid = []
    for combo in itertools.product("()", repeat=2 * n):
        candidate = "".join(combo)
        if _is_valid_parentheses(candidate):
            valid.append(candidate)
    return sorted(valid)


def _brute_force_palindrome_partitions(s):
    if s == "":
        return [[]]
    partitions = []
    n = len(s)
    for mask in range(1 << (n - 1)):
        parts = []
        start = 0
        for cut in range(n - 1):
            if mask & (1 << cut):
                parts.append(s[start : cut + 1])
                start = cut + 1
        parts.append(s[start:])
        if all(part == part[::-1] for part in parts):
            partitions.append(parts)
    return partitions


def _brute_force_subset_sum(nums, target):
    """Reference solver for subset sum (each element used at most once) on non-negative inputs."""
    results = set()
    items = sorted(nums)
    n = len(items)

    def dfs(idx, current, remaining):
        if remaining == 0:
            results.add(tuple(current))
            return
        if idx == n:
            return
        for i in range(idx, n):
            if items[i] > remaining:
                break
            current.append(items[i])
            dfs(i + 1, current, remaining - items[i])
            current.pop()

    dfs(0, [], target)
    return sorted(results)


def test_generate_permutations():
    fn = mod.generate_permutations

    # Hand-checked & edge cases
    assert _normalize_lists(fn([])) == [()]
    assert _normalize_lists(fn([7])) == [(7,)]
    # Template uses `if num not in path:`, so duplicate-only lists cannot reach len(nums)
    assert fn([5, 5, 5]) == []

    # Randomized comparison against itertools.permutations on distinct elements
    rng = random.Random(20261210)
    for _ in range(250):
        arr = rng.sample(range(-10, 15), rng.randint(0, 6))
        actual = _normalize_lists(fn(arr))
        expected = sorted(itertools.permutations(arr))
        assert actual == expected


def test_generate_combinations():
    fn = mod.generate_combinations

    # Edge cases: k=0, n=0, k > n, n=1
    assert _normalize_lists(fn(0, 0)) == [()]
    assert _normalize_lists(fn(3, 0)) == [()]
    assert _normalize_lists(fn(0, 1)) == []
    assert _normalize_lists(fn(1, 1)) == [(1,)]
    assert _normalize_lists(fn(2, 3)) == []

    # Hand-checked & randomized comparison against itertools.combinations(range(1, n + 1), k)
    assert _normalize_lists(fn(4, 2)) == sorted(itertools.combinations([1, 2, 3, 4], 2))

    rng = random.Random(20261211)
    for _ in range(250):
        n = rng.randint(0, 7)
        k = rng.randint(0, n + 1)
        actual = _normalize_lists(fn(n, k))
        expected = sorted(itertools.combinations(range(1, n + 1), k))
        assert actual == expected


def test_combination_sum():
    fn = mod.combination_sum

    # Edge cases
    assert fn([], 5) == []
    assert fn([4], 4) == [[4]]
    assert fn([4], 3) == []
    # Template does not deduplicate repeated candidate values in input
    assert _normalize_lists(fn([2, 2, 2], 4)) == [(2, 2)] * 6

    # Hand-checked case
    assert _normalize_lists(fn([2, 3, 6, 7], 7)) == [(2, 2, 3), (7,)]

    # Randomized comparison against brute force on distinct positive candidates
    rng = random.Random(20261212)
    for _ in range(250):
        candidates = rng.sample(range(1, 12), rng.randint(0, 6))
        target = rng.randint(0, 14)
        actual = _normalize_lists(fn(candidates, target))
        expected = _brute_force_combination_sum(candidates, target)
        assert actual == expected


def test_solve_n_queens():
    fn = mod.solve_n_queens

    # Known counts and edge cases
    assert len(fn(0)) == 1
    assert len(fn(1)) == 1
    assert len(fn(2)) == 0
    assert len(fn(3)) == 0
    assert len(fn(4)) == 2
    assert len(fn(8)) == 92

    for n in (1, 4, 5, 8):
        solutions = fn(n)
        unique_boards = {tuple(board) for board in solutions}
        assert len(unique_boards) == len(solutions)
        for board in solutions:
            assert _is_valid_n_queens(board, n)


def test_generate_parentheses():
    fn = mod.generate_parentheses

    # Edge case n=0 -> Catalan(0) = 1
    assert fn(0) == [""]

    for n in range(0, 8):
        catalan_n = math.comb(2 * n, n) // (n + 1)
        actual = sorted(fn(n))
        assert len(actual) == catalan_n
        assert len(set(actual)) == catalan_n
        assert all(_is_valid_parentheses(s) for s in actual)
        if n <= 6:
            assert actual == _brute_force_parentheses(n)


def test_palindrome_partitioning():
    fn = mod.palindrome_partitioning

    # Edge cases: empty string, single char, all equal chars
    assert fn("") == [[]]
    assert fn("x") == [["x"]]
    assert _normalize_lists(fn("aaa")) == [
        ("a", "a", "a"),
        ("a", "aa"),
        ("aa", "a"),
        ("aaa",),
    ]

    # Hand-checked case
    assert _normalize_lists(fn("aab")) == [("a", "a", "b"), ("aa", "b")]

    # Randomized comparison against brute force
    rng = random.Random(20261213)
    alphabet = ["a", "b", "c"]
    for _ in range(250):
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 7)))
        actual = _normalize_lists(fn(s))
        expected = _normalize_lists(_brute_force_palindrome_partitions(s))
        assert actual == expected


def test_subset_sum():
    fn = mod.subset_sum

    # Edge cases: empty list, single element, all equal values
    assert fn([], 0) == [[]]
    assert fn([], 4) == []
    assert fn([5], 5) == [[5]]
    assert fn([5], 0) == [[]]
    assert fn([5], 2) == []
    # Template emits once per index combination on duplicate elements
    assert _normalize_lists(fn([2, 2, 2], 4)) == [(2, 2)] * 3

    # Hand-checked case
    assert _normalize_lists(fn([1, 2, 3, 4, 5], 5)) == [
        (1, 4),
        (2, 3),
        (5,),
    ]

    # Randomized comparison against brute force on distinct positive inputs
    rng = random.Random(20261214)
    for _ in range(250):
        nums = rng.sample(range(1, 12), rng.randint(0, 7))
        target = rng.randint(0, 14)
        actual = _normalize_lists(fn(nums, target))
        expected = _brute_force_subset_sum(nums, target)
        assert actual == expected