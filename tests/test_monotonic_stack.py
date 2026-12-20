"""Small examples and brute-force checks for the monotonic stack template."""

from random import Random

from tests._loader import load_module

mod = load_module("algorithms/monotonic-stack/template.py")


def test_next_greater_element() -> None:
    assert mod.next_greater_element([]) == []
    assert mod.next_greater_element([2, 2, 1, 4, 3]) == [4, 4, 4, -1, -1]


def test_next_smaller_element() -> None:
    assert mod.next_smaller_element([3]) == [-1]
    assert mod.next_smaller_element([3, 3, 2, 4, 1]) == [2, 2, 1, 1, -1]


def test_previous_greater_element() -> None:
    assert mod.previous_greater_element([4, 4, 4]) == [-1, -1, -1]
    assert mod.previous_greater_element([6, 3, 5, 2, 7]) == [-1, 6, 6, 5, -1]


def test_daily_temperatures() -> None:
    assert mod.daily_temperatures([70]) == [0]
    assert mod.daily_temperatures([72, 72, 70, 73, 71]) == [3, 2, 1, 0, 0]


def test_largest_rectangle_histogram() -> None:
    assert mod.largest_rectangle_histogram([]) == 0
    assert mod.largest_rectangle_histogram([3, 3, 3]) == 9
    assert mod.largest_rectangle_histogram([2, 1, 5, 6, 2, 3]) == 10


def test_trapping_rain_water_stack() -> None:
    assert mod.trapping_rain_water_stack([1, 2, 3]) == 0
    assert mod.trapping_rain_water_stack([4, 2, 0, 3, 2, 5]) == 9


def test_stock_span() -> None:
    assert mod.stock_span([5, 5, 5]) == [1, 2, 3]
    assert mod.stock_span([100, 80, 60, 70, 60, 75, 85]) == [1, 1, 1, 2, 1, 4, 6]


def test_sum_of_subarray_minimums() -> None:
    assert mod.sum_of_subarray_minimums([]) == 0
    assert mod.sum_of_subarray_minimums([3, 1, 2, 4]) == 17
    assert mod.sum_of_subarray_minimums([2, 2]) == 6
    assert mod.sum_of_subarray_minimums([10**9 + 8]) == 1


def test_next_greater_element_circular() -> None:
    assert mod.next_greater_element_circular([7, 7]) == [-1, -1]
    assert mod.next_greater_element_circular([3, 1, 2]) == [-1, 2, 3]


def test_neighbours_and_distances_against_linear_search() -> None:
    rng = Random(52)
    for _ in range(300):
        nums = [rng.randrange(1, 8) for _ in range(rng.randrange(13))]
        greater, smaller, previous, circular, waits, spans = [], [], [], [], [], []
        for i, current in enumerate(nums):
            right = nums[i + 1 :]
            left = nums[:i][::-1]
            greater.append(next((v for v in right if v > current), -1))
            smaller.append(next((v for v in right if v < current), -1))
            previous.append(next((v for v in left if v > current), -1))
            circular.append(next((v for v in right + nums[:i] if v > current), -1))
            waits.append(next((d for d, v in enumerate(right, 1) if v > current), 0))
            spans.append(next((d for d, v in enumerate(left, 1) if v > current), i + 1))

        assert mod.next_greater_element(nums) == greater
        assert mod.next_smaller_element(nums) == smaller
        assert mod.previous_greater_element(nums) == previous
        assert mod.next_greater_element_circular(nums) == circular
        assert mod.daily_temperatures(nums) == waits
        assert mod.stock_span(nums) == spans


def test_areas_and_minimums_against_brute_force() -> None:
    rng = Random(53)
    for _ in range(300):
        heights = [rng.randrange(8) for _ in range(rng.randrange(13))]
        area = total = 0
        for start in range(len(heights)):
            for end in range(start + 1, len(heights) + 1):
                minimum = min(heights[start:end])
                area = max(area, minimum * (end - start))
                total += minimum

        water = sum(min(max(heights[: i + 1]), max(heights[i:])) - h for i, h in enumerate(heights))
        assert mod.largest_rectangle_histogram(heights) == area
        assert mod.sum_of_subarray_minimums(heights) == total % (10**9 + 7)
        assert mod.trapping_rain_water_stack(heights) == water
