"""Unit and randomized brute-force tests for the two pointers template."""

from __future__ import annotations

import random
from itertools import combinations

from tests._loader import load_module

mod = load_module("algorithms/two-pointers/template.py")


# ---------------------------------------------------------------- brute-force references
def brute_three_sum(arr: list[int], target: int) -> set[tuple[int, int, int]]:
    return {tuple(sorted(t)) for t in combinations(arr, 3) if sum(t) == target}


def brute_container(height: list[int]) -> int:
    return max(
        ((j - i) * min(height[i], height[j]) for i, j in combinations(range(len(height)), 2)),
        default=0,
    )


def brute_trap(height: list[int]) -> int:
    water = 0
    for i, h in enumerate(height):
        water += max(0, min(max(height[: i + 1]), max(height[i:])) - h)
    return water


def brute_palindrome(s: str) -> bool:
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


# ---------------------------------------------------------------- two_sum_sorted
def test_two_sum_sorted() -> None:
    assert mod.two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
    assert mod.two_sum_sorted([1, 2, 3, 4, 6], 10) == [3, 4]
    assert mod.two_sum_sorted([-3, -1, 0, 2], -4) == [0, 1]
    # edge cases: no pair, empty, one element, all equal
    assert mod.two_sum_sorted([1, 2, 3], 100) == [-1, -1]
    assert mod.two_sum_sorted([], 0) == [-1, -1]
    assert mod.two_sum_sorted([5], 10) == [-1, -1]
    assert mod.two_sum_sorted([4, 4, 4], 8) in ([0, 1], [0, 2], [1, 2])


def test_two_sum_sorted_random() -> None:
    rng = random.Random(50)
    for _ in range(300):
        arr = sorted(rng.randint(-10, 10) for _ in range(rng.randint(0, 12)))
        target = rng.randint(-20, 20)
        got = mod.two_sum_sorted(arr, target)
        exists = any(a + b == target for a, b in combinations(arr, 2))
        if exists:
            i, j = got
            assert 0 <= i < j < len(arr)
            assert arr[i] + arr[j] == target
        else:
            assert got == [-1, -1]


# ---------------------------------------------------------------- three_sum
def test_three_sum() -> None:
    got = mod.three_sum([-1, 0, 1, 2, -1, -4], 0)
    assert sorted(got) == [[-1, -1, 2], [-1, 0, 1]]
    # duplicates collapse to one triplet
    assert mod.three_sum([0, 0, 0, 0], 0) == [[0, 0, 0]]
    # non-zero target
    assert sorted(mod.three_sum([1, 2, 3, 4, 5], 9)) == [[1, 3, 5], [2, 3, 4]]
    # edge cases: too short, no match
    assert mod.three_sum([], 0) == []
    assert mod.three_sum([1, 2], 3) == []
    assert mod.three_sum([1, 1, 1], 10) == []


def test_three_sum_random() -> None:
    rng = random.Random(51)
    for _ in range(300):
        arr = [rng.randint(-6, 6) for _ in range(rng.randint(0, 10))]
        target = rng.randint(-6, 6)
        expected = brute_three_sum(arr, target)
        got = mod.three_sum(list(arr), target)
        as_tuples = [tuple(t) for t in got]
        assert len(as_tuples) == len(set(as_tuples)), "duplicate triplets"
        assert set(as_tuples) == expected


# ---------------------------------------------------------------- remove_duplicates
def test_remove_duplicates() -> None:
    arr = [1, 1, 2, 2, 3, 4, 4, 5]
    n = mod.remove_duplicates(arr)
    assert n == 5 and arr[:n] == [1, 2, 3, 4, 5]
    # edge cases: empty, one element, all equal, already unique
    assert mod.remove_duplicates([]) == 0
    one = [7]
    assert mod.remove_duplicates(one) == 1 and one == [7]
    same = [3, 3, 3, 3]
    assert mod.remove_duplicates(same) == 1 and same[:1] == [3]
    uniq = [1, 2, 3]
    assert mod.remove_duplicates(uniq) == 3 and uniq == [1, 2, 3]


def test_remove_duplicates_random() -> None:
    rng = random.Random(52)
    for _ in range(300):
        arr = sorted(rng.randint(0, 6) for _ in range(rng.randint(0, 15)))
        expected = sorted(set(arr))
        n = mod.remove_duplicates(arr)
        assert n == len(expected)
        assert arr[:n] == expected


# ---------------------------------------------------------------- valid_palindrome
def test_valid_palindrome() -> None:
    assert mod.valid_palindrome("A man, a plan, a canal: Panama")
    assert not mod.valid_palindrome("race a car")
    assert mod.valid_palindrome("No 'x' in Nixon")
    assert mod.valid_palindrome("0P0")
    assert not mod.valid_palindrome("0P")
    # edge cases: empty, one char, only punctuation
    assert mod.valid_palindrome("")
    assert mod.valid_palindrome("a")
    assert mod.valid_palindrome(".,!? ")


def test_valid_palindrome_random() -> None:
    rng = random.Random(53)
    alphabet = "abAB01 ,.!"
    for _ in range(300):
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 10)))
        assert mod.valid_palindrome(s) == brute_palindrome(s), repr(s)


# ---------------------------------------------------------------- container_with_most_water
def test_container_with_most_water() -> None:
    assert mod.container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert mod.container_with_most_water([1, 1]) == 1
    assert mod.container_with_most_water([4, 3, 2, 1, 4]) == 16
    # edge cases: empty, one bar, all equal, zeros
    assert mod.container_with_most_water([]) == 0
    assert mod.container_with_most_water([5]) == 0
    assert mod.container_with_most_water([3, 3, 3, 3]) == 9
    assert mod.container_with_most_water([0, 0, 0]) == 0


def test_container_with_most_water_random() -> None:
    rng = random.Random(54)
    for _ in range(300):
        height = [rng.randint(0, 10) for _ in range(rng.randint(0, 12))]
        assert mod.container_with_most_water(height) == brute_container(height), height


# ---------------------------------------------------------------- trapping_rain_water
def test_trapping_rain_water() -> None:
    assert mod.trapping_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert mod.trapping_rain_water([4, 2, 0, 3, 2, 5]) == 9
    # edge cases: empty, one bar, flat, monotonic
    assert mod.trapping_rain_water([]) == 0
    assert mod.trapping_rain_water([3]) == 0
    assert mod.trapping_rain_water([2, 2, 2]) == 0
    assert mod.trapping_rain_water([1, 2, 3, 4]) == 0
    assert mod.trapping_rain_water([4, 3, 2, 1]) == 0


def test_trapping_rain_water_random() -> None:
    rng = random.Random(55)
    for _ in range(300):
        height = [rng.randint(0, 8) for _ in range(rng.randint(0, 14))]
        assert mod.trapping_rain_water(height) == brute_trap(height), height


# ---------------------------------------------------------------- sort_colors
def test_sort_colors() -> None:
    nums = [2, 0, 2, 1, 1, 0]
    assert mod.sort_colors(nums) is None  # sorts in place
    assert nums == [0, 0, 1, 1, 2, 2]
    # edge cases: empty, one element, all equal, already sorted
    for case in ([], [1], [2, 2, 2], [0, 1, 2]):
        nums = list(case)
        mod.sort_colors(nums)
        assert nums == sorted(case)


def test_sort_colors_random() -> None:
    rng = random.Random(56)
    for _ in range(300):
        nums = [rng.randint(0, 2) for _ in range(rng.randint(0, 20))]
        expected = sorted(nums)
        mod.sort_colors(nums)
        assert nums == expected
