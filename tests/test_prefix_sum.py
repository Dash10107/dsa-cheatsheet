import pytest

from tests._loader import load_module

prefix = load_module("algorithms/prefix-sum/template.py")


@pytest.mark.parametrize("nums", [[], [4, -4]])
def test_divisible_subarrays_reject_zero(nums):
    with pytest.raises(ValueError, match="nonzero"):
        prefix.subarrays_div_by_k(nums, 0)


@pytest.mark.parametrize(("divisor", "expected"), [(5, 7), (-5, 7), (1, 21)])
def test_divisible_subarrays(divisor, expected):
    assert prefix.subarrays_div_by_k([4, 5, 0, -2, -3, 1], divisor) == expected
    assert prefix.subarrays_div_by_k([], divisor) == 0


@pytest.mark.parametrize(("nums", "k"), [([2000000000, 2000000000], 3), ([2], 2147483647)])
def test_divisible_subarrays_no_overflow(nums, k):
    assert prefix.subarrays_div_by_k(nums, k) == 0
