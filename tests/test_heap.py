"""Unit and randomized tests for the heap Python template."""

from __future__ import annotations

import random
import statistics
from collections import Counter

from tests._loader import load_module

heap_mod = load_module("data-structures/heap/template.py")


# --- MinHeap / MaxHeap -------------------------------------------------------


def test_min_heap_pops_smallest_first() -> None:
    h = heap_mod.MinHeap()
    for val in [5, 1, 3, 1]:
        h.push(val)
    assert h.size() == 4
    assert h.peek() == 1
    assert [h.pop() for _ in range(4)] == [1, 1, 3, 5]
    assert h.is_empty()


def test_min_heap_empty() -> None:
    h = heap_mod.MinHeap()
    assert h.is_empty()
    assert h.size() == 0
    assert h.pop() is None
    assert h.peek() is None


def test_max_heap_pops_largest_first() -> None:
    h = heap_mod.MaxHeap()
    for val in [5, 1, 3, 5, -2]:
        h.push(val)
    assert h.size() == 5
    assert h.peek() == 5
    assert [h.pop() for _ in range(5)] == [5, 5, 3, 1, -2]
    assert h.is_empty()


def test_max_heap_empty() -> None:
    h = heap_mod.MaxHeap()
    assert h.is_empty()
    assert h.pop() is None
    assert h.peek() is None


def test_heaps_match_sorted_order_on_random_input() -> None:
    rng = random.Random(7)
    for _ in range(200):
        values = [rng.randint(-50, 50) for _ in range(rng.randint(1, 30))]
        min_heap = heap_mod.MinHeap()
        max_heap = heap_mod.MaxHeap()
        for val in values:
            min_heap.push(val)
            max_heap.push(val)
        assert [min_heap.pop() for _ in values] == sorted(values)
        assert [max_heap.pop() for _ in values] == sorted(values, reverse=True)


# --- MedianFinder ------------------------------------------------------------


def test_median_finder_odd_and_even_counts() -> None:
    mf = heap_mod.MedianFinder()
    mf.add_num(1)
    assert mf.find_median() == 1
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2


def test_median_finder_all_equal_values() -> None:
    mf = heap_mod.MedianFinder()
    for _ in range(5):
        mf.add_num(4)
        assert mf.find_median() == 4


def test_median_finder_matches_statistics_median() -> None:
    rng = random.Random(11)
    for _ in range(100):
        mf = heap_mod.MedianFinder()
        seen = []
        for _ in range(rng.randint(1, 40)):
            num = rng.randint(-100, 100)
            mf.add_num(num)
            seen.append(num)
            assert mf.find_median() == statistics.median(seen)


# --- find_kth_largest --------------------------------------------------------


def test_find_kth_largest() -> None:
    assert heap_mod.find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert heap_mod.find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert heap_mod.find_kth_largest([7], 1) == 7
    assert heap_mod.find_kth_largest([2, 2, 2], 3) == 2


def test_find_kth_largest_matches_sorting() -> None:
    rng = random.Random(13)
    for _ in range(300):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(1, 25))]
        k = rng.randint(1, len(nums))
        assert heap_mod.find_kth_largest(nums, k) == sorted(nums, reverse=True)[k - 1]


# --- merge_sorted_arrays -----------------------------------------------------


def test_merge_sorted_arrays() -> None:
    assert heap_mod.merge_sorted_arrays([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert heap_mod.merge_sorted_arrays([[1, 2, 3]]) == [1, 2, 3]


def test_merge_sorted_arrays_empty_inputs() -> None:
    assert heap_mod.merge_sorted_arrays([]) == []
    assert heap_mod.merge_sorted_arrays([[], []]) == []
    assert heap_mod.merge_sorted_arrays([[], [2], []]) == [2]


def test_merge_sorted_arrays_matches_sorting() -> None:
    rng = random.Random(17)
    for _ in range(300):
        arrays = [
            sorted(rng.randint(-30, 30) for _ in range(rng.randint(0, 8)))
            for _ in range(rng.randint(0, 6))
        ]
        expected = sorted(val for arr in arrays for val in arr)
        assert heap_mod.merge_sorted_arrays(arrays) == expected


# --- top_k_frequent ----------------------------------------------------------


def test_top_k_frequent() -> None:
    assert heap_mod.top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert heap_mod.top_k_frequent([1], 1) == [1]
    assert heap_mod.top_k_frequent([4, 4, 5], 5) == [4, 5]  # k larger than distinct count


def test_top_k_frequent_matches_counter() -> None:
    rng = random.Random(19)
    for _ in range(300):
        nums = [rng.randint(0, 6) for _ in range(rng.randint(1, 30))]
        counts = Counter(nums)
        k = rng.randint(1, len(counts))
        result = heap_mod.top_k_frequent(nums, k)

        assert len(result) == k
        assert len(set(result)) == k
        result_counts = [counts[num] for num in result]
        # Most frequent first, and nothing left out is more frequent than what was kept.
        assert result_counts == sorted(result_counts, reverse=True)
        assert result_counts == sorted(counts.values(), reverse=True)[:k]


# --- kth_smallest_in_matrix --------------------------------------------------


def test_kth_smallest_in_matrix() -> None:
    matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    assert heap_mod.kth_smallest_in_matrix(matrix, 1) == 1
    assert heap_mod.kth_smallest_in_matrix(matrix, 8) == 13
    assert heap_mod.kth_smallest_in_matrix(matrix, 9) == 15
    assert heap_mod.kth_smallest_in_matrix([[-5]], 1) == -5


def test_kth_smallest_in_matrix_empty() -> None:
    assert heap_mod.kth_smallest_in_matrix([], 1) == -1
    assert heap_mod.kth_smallest_in_matrix([[]], 1) == -1


def test_kth_smallest_in_matrix_matches_sorting() -> None:
    rng = random.Random(23)
    for _ in range(200):
        n = rng.randint(1, 6)
        # Rows and columns sorted: start from a random grid and take prefix maxima.
        matrix = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                up = matrix[i - 1][j] if i else matrix[i][j]
                left = matrix[i][j - 1] if j else matrix[i][j]
                matrix[i][j] = max(matrix[i][j], up, left)
        flat = sorted(val for row in matrix for val in row)
        k = rng.randint(1, n * n)
        assert heap_mod.kth_smallest_in_matrix(matrix, k) == flat[k - 1]


# --- sliding_window_maximum --------------------------------------------------


def test_sliding_window_maximum() -> None:
    assert heap_mod.sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert heap_mod.sliding_window_maximum([4], 1) == [4]
    assert heap_mod.sliding_window_maximum([2, 2, 2], 2) == [2, 2]
    assert heap_mod.sliding_window_maximum([1, 2, 3], 3) == [3]


def test_sliding_window_maximum_empty_input() -> None:
    assert heap_mod.sliding_window_maximum([], 3) == []


def test_sliding_window_maximum_matches_bruteforce() -> None:
    rng = random.Random(29)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 25))]
        k = rng.randint(1, len(nums))
        expected = [max(nums[i : i + k]) for i in range(len(nums) - k + 1)]
        assert heap_mod.sliding_window_maximum(nums, k) == expected
