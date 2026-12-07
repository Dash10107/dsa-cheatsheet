"""Unit tests for core utility modules under utils/."""

from __future__ import annotations

import math

import pytest

from tests._loader import load_module

array_utils = load_module("utils/array_utils.py")
bit_utils = load_module("utils/bit_utils.py")
combinatorics = load_module("utils/combinatorics.py")
fast_mod_exp = load_module("utils/fast_mod_exp.py")
gcd_lcm = load_module("utils/gcd_lcm.py")


def test_array_utils() -> None:
    assert array_utils.rotate_left([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
    assert array_utils.rotate_right([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert array_utils.rotate_left([], 3) == []
    assert array_utils.reverse([1, 2, 3]) == [3, 2, 1]
    assert array_utils.prefix_min([3, 1, 4, 1, 5]) == [3, 1, 1, 1, 1]
    assert array_utils.prefix_max([3, 1, 4, 1, 5]) == [3, 3, 4, 4, 5]
    assert array_utils.suffix_min([3, 1, 4, 1, 5]) == [1, 1, 1, 1, 5]
    assert array_utils.suffix_max([3, 1, 4, 1, 5]) == [5, 5, 5, 5, 5]
    assert array_utils.is_sorted([1, 2, 2, 5])
    assert not array_utils.is_sorted([1, 3, 2])


def test_bit_utils() -> None:
    assert bit_utils.count_set_bits(0) == 0
    assert bit_utils.count_set_bits(0b101101) == 4
    assert bit_utils.is_power_of_two(1)
    assert bit_utils.is_power_of_two(1024)
    assert not bit_utils.is_power_of_two(0)
    assert not bit_utils.is_power_of_two(6)
    assert bit_utils.get_bit(0b1010, 1) == 1
    assert bit_utils.get_bit(0b1010, 2) == 0
    assert bit_utils.set_bit(0b1000, 1) == 0b1010
    assert bit_utils.unset_bit(0b1010, 1) == 0b1000
    assert bit_utils.toggle_bit(0b1010, 0) == 0b1011
    assert bit_utils.lowest_set_bit(12) == 4
    assert bit_utils.bit_length(8) == 4


def test_combinatorics() -> None:
    mod = 10**9 + 7
    assert combinatorics.factorial(6) == 720
    assert combinatorics.nCr(10, 3) == 120
    assert combinatorics.nPr(5, 3) == 60
    assert combinatorics.mod_nCr(10, 3, mod) == 120
    assert combinatorics.mod_nCr(50, 25, mod) == math.comb(50, 25) % mod
    assert combinatorics.catalan_number(5) == 42
    assert combinatorics.mod_catalan_number(5, mod) == 42


def test_fast_mod_exp_and_primes() -> None:
    mod = 10**9 + 7
    assert fast_mod_exp.fast_modular_exponentiation(2, 10, 1000) == 24
    assert fast_mod_exp.fast_modular_exponentiation(3, 100, mod) == pow(3, 100, mod)
    assert fast_mod_exp.is_prime(97)
    assert not fast_mod_exp.is_prime(1)
    assert not fast_mod_exp.is_prime(91)
    assert fast_mod_exp.sieve_of_eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    inv = fast_mod_exp.modular_inverse_fermat(7, mod)
    assert (7 * inv) % mod == 1


@pytest.mark.parametrize("a,b", [(48, 18), (1071, 462), (17, 31), (0, 5)])
def test_gcd_lcm(a: int, b: int) -> None:
    assert gcd_lcm.gcd(a, b) == math.gcd(a, b)
    if a > 0 and b > 0:
        assert gcd_lcm.lcm(a, b) == math.lcm(a, b)
    g, x, y = gcd_lcm.extended_gcd(a, b)
    assert g == math.gcd(a, b)
    assert a * x + b * y == g


def test_crt_and_totient() -> None:
    assert gcd_lcm.euler_totient(1) == 1
    assert gcd_lcm.euler_totient(12) == 4
    assert gcd_lcm.euler_totient(13) == 12
    # x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7) -> x = 23
    x = gcd_lcm.chinese_remainder_theorem([2, 3, 2], [3, 5, 7])
    assert x % 3 == 2 and x % 5 == 3 and x % 7 == 2
