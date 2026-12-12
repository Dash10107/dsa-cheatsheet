"""Unit and randomized brute-force tests for algorithms/monotonic-queue/template.py."""

from __future__ import annotations

import random
import statistics
from collections import Counter, deque
from collections.abc import Callable

import pytest

from tests._loader import load_module

mq_mod = load_module("algorithms/monotonic-queue/template.py")
MonotonicQueue = mq_mod.MonotonicQueue
MonotonicDecreasingQueue = mq_mod.MonotonicDecreasingQueue
MonotonicIncreasingQueue = mq_mod.MonotonicIncreasingQueue


# ---------------------------------------------------------------------------
# Helpers & Brute-force Oracles
# ---------------------------------------------------------------------------


def _brute_sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k <= 0 or k > len(nums):
        return []
    return [max(nums[i : i + k]) for i in range(len(nums) - k + 1)]


def _oracle_first_unique_character(s: str) -> int:
    freq = Counter(s)
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1


def _brute_max_consecutive_ones_ii(nums: list[int]) -> int:
    n = len(nums)
    best = 0
    for i in range(n):
        zeros = 0
        for j in range(i, n):
            if nums[j] == 0:
                zeros += 1
            if zeros > 1:
                break
            best = max(best, j - i + 1)
    return best


def _oracle_sliding_window_median(nums: list[int], k: int) -> list[float]:
    if not nums or k <= 0 or k > len(nums):
        return []
    return [float(statistics.median(nums[i : i + k])) for i in range(len(nums) - k + 1)]


def _assert_randomized_monotonic_queue(
    queue_cls: type,
    query_method: str,
    oracle_fn: Callable[[deque[int]], int],
) -> None:
    rng = random.Random(2026)

    for _ in range(60):
        mq = queue_cls()
        window: deque[int] = deque()

        for _ in range(150):
            # Bias toward push when empty; also exercise pop and extremum queries.
            if not window or rng.random() < 0.6:
                val = rng.randint(-20, 20)
                mq.push(val)
                window.append(val)
            else:
                out_val = window.popleft()
                mq.pop(out_val)

            expected = oracle_fn(window) if window else None
            assert getattr(mq, query_method)() == expected

        while window:
            out_val = window.popleft()
            mq.pop(out_val)
            expected = oracle_fn(window) if window else None
            assert getattr(mq, query_method)() == expected


# ---------------------------------------------------------------------------
# MonotonicQueue & MonotonicDecreasingQueue
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("queue_cls", [MonotonicQueue, MonotonicDecreasingQueue])
def test_max_monotonic_queue_empty_and_single(queue_cls: type) -> None:
    mq = queue_cls()
    assert mq.max() is None
    mq.pop(10)  # popping from empty queue is a safe no-op
    assert mq.max() is None

    mq.push(42)
    assert mq.max() == 42
    mq.pop(99)  # popping non-front value does not remove 42
    assert mq.max() == 42
    mq.pop(42)
    assert mq.max() is None


@pytest.mark.parametrize("queue_cls", [MonotonicQueue, MonotonicDecreasingQueue])
def test_max_monotonic_queue_streams_duplicates_and_negatives(queue_cls: type) -> None:
    # Strictly increasing stream evicts previous smaller elements
    mq = queue_cls()
    for val in [1, 2, 3, 4]:
        mq.push(val)
        assert mq.max() == val
    mq.pop(1)  # already evicted
    assert mq.max() == 4
    mq.pop(4)
    assert mq.max() is None

    # Strictly decreasing stream retains all elements
    mq = queue_cls()
    for val in [5, 3, 1, -2, -7]:
        mq.push(val)
        assert mq.max() == 5
    mq.pop(5)
    assert mq.max() == 3
    mq.pop(3)
    assert mq.max() == 1
    mq.pop(1)
    assert mq.max() == -2
    mq.pop(-2)
    assert mq.max() == -7
    mq.pop(-7)
    assert mq.max() is None

    # Duplicate maximums are preserved on push (<) so first pop does not clear max
    mq = queue_cls()
    for val in [-3, 5, 5, 2]:
        mq.push(val)
    assert mq.max() == 5
    mq.pop(-3)  # already evicted
    assert mq.max() == 5
    mq.pop(5)  # removes only the first 5
    assert mq.max() == 5
    mq.pop(5)  # removes the second 5
    assert mq.max() == 2
    mq.pop(2)
    assert mq.max() is None


@pytest.mark.parametrize("queue_cls", [MonotonicQueue, MonotonicDecreasingQueue])
def test_max_monotonic_queue_randomized(queue_cls: type) -> None:
    _assert_randomized_monotonic_queue(queue_cls, "max", max)


# ---------------------------------------------------------------------------
# MonotonicIncreasingQueue
# ---------------------------------------------------------------------------


def test_min_monotonic_queue_empty_and_single() -> None:
    mq = MonotonicIncreasingQueue()
    assert mq.min() is None
    mq.pop(10)
    assert mq.min() is None

    mq.push(-7)
    assert mq.min() == -7
    mq.pop(0)
    assert mq.min() == -7
    mq.pop(-7)
    assert mq.min() is None


def test_min_monotonic_queue_streams_duplicates_and_negatives() -> None:
    # Strictly decreasing stream evicts previous larger elements
    mq = MonotonicIncreasingQueue()
    for val in [4, 3, 2, -1]:
        mq.push(val)
        assert mq.min() == val
    mq.pop(4)  # already evicted
    assert mq.min() == -1
    mq.pop(-1)
    assert mq.min() is None

    # Strictly increasing stream retains all elements
    mq = MonotonicIncreasingQueue()
    for val in [-5, -2, 0, 3]:
        mq.push(val)
        assert mq.min() == -5
    mq.pop(-5)
    assert mq.min() == -2
    mq.pop(-2)
    assert mq.min() == 0
    mq.pop(0)
    assert mq.min() == 3
    mq.pop(3)
    assert mq.min() is None

    # Duplicate minimums are preserved on push (>) so first pop does not clear min
    mq = MonotonicIncreasingQueue()
    for val in [4, -1, -1, 3]:
        mq.push(val)
    assert mq.min() == -1
    mq.pop(4)  # already evicted
    assert mq.min() == -1
    mq.pop(-1)  # removes only the first -1
    assert mq.min() == -1
    mq.pop(-1)  # removes the second -1
    assert mq.min() == 3
    mq.pop(3)
    assert mq.min() is None


def test_min_monotonic_queue_randomized() -> None:
    _assert_randomized_monotonic_queue(MonotonicIncreasingQueue, "min", min)


# ---------------------------------------------------------------------------
# sliding_window_maximum
# ---------------------------------------------------------------------------


def test_sliding_window_maximum_edge_cases_and_patterns() -> None:
    assert mq_mod.sliding_window_maximum([], 3) == []
    assert mq_mod.sliding_window_maximum([], 0) == []
    assert mq_mod.sliding_window_maximum([1, 2, 3], 0) == []
    assert mq_mod.sliding_window_maximum([1, 2, 3], -2) == []
    assert mq_mod.sliding_window_maximum([1, 2, 3], 4) == []

    # k = 1 and k = len(nums)
    assert mq_mod.sliding_window_maximum([5], 1) == [5]
    assert mq_mod.sliding_window_maximum([3, -1, 4, 1, 5], 1) == [3, -1, 4, 1, 5]
    assert mq_mod.sliding_window_maximum([3, -1, 4, 1, 5], 5) == [5]
    assert mq_mod.sliding_window_maximum([-9, -3, -7], 3) == [-3]

    # Strictly increasing, strictly decreasing, duplicates, negatives
    assert mq_mod.sliding_window_maximum([1, 2, 3, 4, 5], 3) == [3, 4, 5]
    assert mq_mod.sliding_window_maximum([5, 4, 3, 2, 1], 3) == [5, 4, 3]
    assert mq_mod.sliding_window_maximum([7, 7, 7, 7], 2) == [7, 7, 7]
    assert mq_mod.sliding_window_maximum([-5, -2, -8, -1, -3], 2) == [-2, -2, -1, -1]
    assert mq_mod.sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]


def test_sliding_window_maximum_randomized_against_brute_force() -> None:
    rng = random.Random(2026)

    for _ in range(300):
        n = rng.randint(1, 60)
        nums = [rng.randint(-100, 100) for _ in range(n)]
        k = rng.randint(1, n)
        assert mq_mod.sliding_window_maximum(nums, k) == _brute_sliding_window_maximum(nums, k)


# ---------------------------------------------------------------------------
# first_unique_character
# ---------------------------------------------------------------------------


def test_first_unique_character_edge_cases_and_patterns() -> None:
    assert mq_mod.first_unique_character("") == -1
    assert mq_mod.first_unique_character("aabbcc") == -1
    assert mq_mod.first_unique_character("z") == 0
    assert mq_mod.first_unique_character("leetcode") == 0
    assert mq_mod.first_unique_character("aabbcd") == 4
    assert mq_mod.first_unique_character("loveleetcode") == 2
    assert mq_mod.first_unique_character("Aa1aA21") == 5  # '2' at index 5; case-sensitive + digits


def test_first_unique_character_randomized_against_counter() -> None:
    rng = random.Random(2026)
    alphabet = "abcABC0123"

    for _ in range(300):
        length = rng.randint(0, 60)
        chars = rng.sample(alphabet, k=rng.randint(1, len(alphabet)))
        s = "".join(rng.choice(chars) for _ in range(length))
        assert mq_mod.first_unique_character(s) == _oracle_first_unique_character(s)


# ---------------------------------------------------------------------------
# max_consecutive_ones_ii
# ---------------------------------------------------------------------------


def test_max_consecutive_ones_ii_edge_cases_and_patterns() -> None:
    assert mq_mod.max_consecutive_ones_ii([]) == 0
    assert mq_mod.max_consecutive_ones_ii([0]) == 1
    assert mq_mod.max_consecutive_ones_ii([1]) == 1
    assert mq_mod.max_consecutive_ones_ii([0, 0, 0]) == 1
    assert mq_mod.max_consecutive_ones_ii([1, 1, 1]) == 3

    # Flipping one 0 bridges two 1-blocks vs isolated 0s
    assert mq_mod.max_consecutive_ones_ii([1, 0, 1, 1, 0]) == 4
    assert mq_mod.max_consecutive_ones_ii([1, 0, 1, 1, 0, 1]) == 4
    assert mq_mod.max_consecutive_ones_ii([1, 1, 0, 0, 1, 1, 1, 0, 1]) == 5


def test_max_consecutive_ones_ii_randomized_against_brute_force() -> None:
    rng = random.Random(2026)

    for _ in range(300):
        n = rng.randint(0, 60)
        nums = [rng.randint(0, 1) for _ in range(n)]
        assert mq_mod.max_consecutive_ones_ii(nums) == _brute_max_consecutive_ones_ii(nums)


# ---------------------------------------------------------------------------
# sliding_window_median
# ---------------------------------------------------------------------------


def test_sliding_window_median_edge_cases_and_patterns() -> None:
    assert mq_mod.sliding_window_median([], 3) == []
    assert mq_mod.sliding_window_median([], 0) == []
    assert mq_mod.sliding_window_median([1, 2, 3], 0) == []
    assert mq_mod.sliding_window_median([1, 2, 3], -1) == []
    assert mq_mod.sliding_window_median([1, 2, 3], 5) == []

    # k = 1 (odd) and k = 2 (even)
    assert mq_mod.sliding_window_median([4, -1, 7], 1) == [4, -1, 7]
    assert mq_mod.sliding_window_median([1, 2, 3, 4], 2) == pytest.approx([1.5, 2.5, 3.5])

    # Odd and even window sizes with duplicates and negatives
    assert mq_mod.sliding_window_median([1, 3, -1, -3, 5, 3, 6, 7], 3) == pytest.approx(
        [1, -1, -1, 3, 5, 6]
    )
    assert mq_mod.sliding_window_median([1, 2, 3, 4, 2, 3, 1, 4, 2], 4) == pytest.approx(
        [2.5, 2.5, 3.0, 2.5, 2.5, 2.5]
    )
    assert mq_mod.sliding_window_median([5, 5, 5, 5], 4) == pytest.approx([5.0])
    assert mq_mod.sliding_window_median([-10, -2, -5, -1, -8], 5) == pytest.approx([-5])

    # Large integer values (no 32-bit overflow or precision drift)
    big = 2**31 - 1
    assert mq_mod.sliding_window_median([big, big], 2) == pytest.approx([float(big)])
    assert mq_mod.sliding_window_median([big, big - 1, -big], 2) == pytest.approx(
        [(big + big - 1) / 2, -0.5]
    )


def test_sliding_window_median_randomized_against_statistics() -> None:
    rng = random.Random(2026)

    for i in range(300):
        n = rng.randint(1, 50)
        nums = [rng.randint(-100, 100) for _ in range(n)]
        # Alternate bias to ensure both odd and even k are thoroughly exercised
        if n >= 2:
            candidates = [k for k in range(1, n + 1) if k % 2 == i % 2]
            k = rng.choice(candidates) if candidates else rng.randint(1, n)
        else:
            k = 1
        assert mq_mod.sliding_window_median(nums, k) == pytest.approx(
            _oracle_sliding_window_median(nums, k)
        )
