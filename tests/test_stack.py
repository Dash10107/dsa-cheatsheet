"""Unit and randomized tests for the stack Python template."""

from __future__ import annotations

import random

from tests._loader import load_module

stack_mod = load_module("data-structures/stack/template.py")


# --- Stack / MinStack --------------------------------------------------------


def test_stack_lifo_and_empty() -> None:
    st = stack_mod.Stack()
    assert st.is_empty()
    assert st.size() == 0
    assert st.pop() is None
    assert st.peek() is None

    for val in [10, 20, 30]:
        st.push(val)
    assert st.size() == 3
    assert st.peek() == 30
    assert [st.pop(), st.pop(), st.pop(), st.pop()] == [30, 20, 10, None]
    assert st.is_empty()


def test_min_stack_tracks_minimum_with_duplicates() -> None:
    ms = stack_mod.MinStack()
    assert ms.top() is None
    assert ms.get_min() is None
    assert ms.pop() is None

    for val in [3, 1, 1, 2]:
        ms.push(val)
    assert ms.get_min() == 1
    assert ms.pop() == 2
    assert ms.get_min() == 1
    assert ms.pop() == 1
    assert ms.get_min() == 1
    assert ms.pop() == 1
    assert ms.get_min() == 3


# --- Common stack operations -------------------------------------------------


def test_valid_parentheses() -> None:
    assert stack_mod.valid_parentheses("()[]{}") is True
    assert stack_mod.valid_parentheses("{[()]}") is True
    assert stack_mod.valid_parentheses("(]") is False
    assert stack_mod.valid_parentheses("([)]") is False
    assert stack_mod.valid_parentheses("") is True


def test_daily_temperatures() -> None:
    assert stack_mod.daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1,
        1,
        4,
        2,
        1,
        1,
        0,
        0,
    ]
    assert stack_mod.daily_temperatures([30, 20, 10]) == [0, 0, 0]
    assert stack_mod.daily_temperatures([]) == []


def test_evaluate_reverse_polish_notation() -> None:
    assert stack_mod.evaluate_reverse_polish_notation(["2", "1", "+", "3", "*"]) == 9
    assert stack_mod.evaluate_reverse_polish_notation(["4", "13", "5", "/", "+"]) == 6
    assert stack_mod.evaluate_reverse_polish_notation(["6", "-132", "/"]) == 0
    assert stack_mod.evaluate_reverse_polish_notation([]) == 0


def test_evaluate_reverse_polish_notation_truncates_toward_zero() -> None:
    assert stack_mod.evaluate_reverse_polish_notation(["-7", "2", "/"]) == -3
    assert stack_mod.evaluate_reverse_polish_notation(["7", "-2", "/"]) == -3


# --- next_greater_element ----------------------------------------------------


def _naive_next_greater(nums1: list[int], nums2: list[int]) -> list[int]:
    result: list[int] = []
    for target in nums1:
        try:
            start = nums2.index(target)
        except ValueError:
            result.append(-1)
            continue
        found = -1
        for candidate in nums2[start + 1 :]:
            if candidate > target:
                found = candidate
                break
        result.append(found)
    return result


def test_next_greater_element_examples() -> None:
    assert stack_mod.next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert stack_mod.next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]


def test_next_greater_element_empty_and_missing() -> None:
    assert stack_mod.next_greater_element([], []) == []
    assert stack_mod.next_greater_element([], [1, 2, 3]) == []
    assert stack_mod.next_greater_element([1, 2], []) == [-1, -1]
    assert stack_mod.next_greater_element([99, 2], [1, 2, 5]) == [-1, 5]


def test_next_greater_element_no_greater_and_negatives() -> None:
    assert stack_mod.next_greater_element([5, 4, 3, 2, 1], [5, 4, 3, 2, 1]) == [-1, -1, -1, -1, -1]
    assert stack_mod.next_greater_element([7], [7]) == [-1]
    assert stack_mod.next_greater_element([-5, -2, -3, 0], [-5, -2, -3, 0]) == [-2, 0, 0, -1]


def test_next_greater_element_duplicates() -> None:
    assert stack_mod.next_greater_element([2, 2, 1], [2, 2, 5, 1]) == [5, 5, -1]
    assert stack_mod.next_greater_element([3, 3], [3, 3, 3]) == [-1, -1]
    assert stack_mod.next_greater_element([2], [2, 3, 2, 5]) == [3]


def test_next_greater_element_matches_naive_on_random_inputs() -> None:
    rng = random.Random(42)
    for _ in range(200):
        n2 = rng.randint(0, 30)
        nums2 = rng.sample(range(-50, 51), n2)
        n1 = rng.randint(0, n2)
        nums1 = rng.sample(nums2, n1)
        assert stack_mod.next_greater_element(nums1, nums2) == _naive_next_greater(nums1, nums2)


def _naive_daily_temperatures(temps: list[int]) -> list[int]:
    result = []
    for i in range(len(temps)):
        wait = 0
        for j in range(i + 1, len(temps)):  # look at the following days
            if temps[j] > temps[i]:  # first warmer day
                wait = j - i
                break
        result.append(wait)
    return result


def test_daily_temperatures_matches_naive_on_random_inputs() -> None:
    rng = random.Random(77)
    for _ in range(300):
        temps = [rng.randint(30, 40) for _ in range(rng.randint(0, 20))]
        assert stack_mod.daily_temperatures(temps) == _naive_daily_temperatures(temps)
