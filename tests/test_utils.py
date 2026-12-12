"""Unit tests for core utility modules under utils/."""

from __future__ import annotations

import math
import random

import pytest

from tests._loader import load_module

array_utils = load_module("utils/array_utils.py")
bit_utils = load_module("utils/bit_utils.py")
combinatorics = load_module("utils/combinatorics.py")
fast_mod_exp = load_module("utils/fast_mod_exp.py")
gcd_lcm = load_module("utils/gcd_lcm.py")


# ---------------------------------------------------------------------------
# array_utils
# ---------------------------------------------------------------------------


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


def test_array_utils_edge_cases() -> None:
    # Empty arrays
    for k in (-5, 0, 1, 10):
        assert array_utils.rotate_left([], k) == []
        assert array_utils.rotate_right([], k) == []
    assert array_utils.reverse([]) == []
    assert array_utils.prefix_min([]) == []
    assert array_utils.prefix_max([]) == []
    assert array_utils.suffix_min([]) == []
    assert array_utils.suffix_max([]) == []
    assert array_utils.is_sorted([])

    # Single-element arrays
    for k in (-7, 0, 1, 8):
        assert array_utils.rotate_left([42], k) == [42]
        assert array_utils.rotate_right([42], k) == [42]
    assert array_utils.reverse([42]) == [42]
    assert array_utils.prefix_min([42]) == [42]
    assert array_utils.prefix_max([42]) == [42]
    assert array_utils.suffix_min([42]) == [42]
    assert array_utils.suffix_max([42]) == [42]
    assert array_utils.is_sorted([42])

    # k == 0, k > len(arr), negative k
    arr = [10, 20, 30, 40]
    assert array_utils.rotate_left(arr, 0) == [10, 20, 30, 40]
    assert array_utils.rotate_right(arr, 0) == [10, 20, 30, 40]
    assert array_utils.rotate_left(arr, 6) == [30, 40, 10, 20]
    assert array_utils.rotate_right(arr, 6) == [30, 40, 10, 20]
    assert array_utils.rotate_left(arr, -1) == [40, 10, 20, 30]
    assert array_utils.rotate_right(arr, -1) == [20, 30, 40, 10]

    # Large values beyond 1e18 should not be clamped by suffix_min / suffix_max
    huge = 10**20
    assert array_utils.suffix_min([huge, huge + 5]) == [huge, huge + 5]
    assert array_utils.suffix_max([-huge - 5, -huge]) == [-huge, -huge]


def test_array_utils_randomized() -> None:
    rng = random.Random(42)
    for _ in range(50):
        n = rng.randint(0, 25)
        arr = [rng.randint(-100, 100) for _ in range(n)]
        k = rng.randint(-50, 50)
        if n == 0:
            assert array_utils.rotate_left(arr, k) == []
            assert array_utils.rotate_right(arr, k) == []
        else:
            shift = k % n
            assert array_utils.rotate_left(arr, k) == arr[shift:] + arr[:shift]
            rshift = (-k) % n
            assert array_utils.rotate_right(arr, k) == arr[rshift:] + arr[:rshift]
            assert array_utils.prefix_min(arr) == [min(arr[: i + 1]) for i in range(n)]
            assert array_utils.prefix_max(arr) == [max(arr[: i + 1]) for i in range(n)]
            assert array_utils.suffix_min(arr) == [min(arr[i:]) for i in range(n)]
            assert array_utils.suffix_max(arr) == [max(arr[i:]) for i in range(n)]
        assert array_utils.reverse(arr) == list(reversed(arr))
        assert array_utils.is_sorted(arr) == (arr == sorted(arr))


# ---------------------------------------------------------------------------
# bit_utils
# ---------------------------------------------------------------------------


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
    assert bit_utils.highest_set_bit(12) == 8
    assert bit_utils.bit_length(8) == 4


def test_bit_utils_edge_cases() -> None:
    # Zero
    assert bit_utils.count_set_bits(0) == 0
    assert not bit_utils.is_power_of_two(0)
    assert bit_utils.lowest_set_bit(0) == 0
    assert bit_utils.highest_set_bit(0) == 0
    assert bit_utils.bit_length(0) == 0
    assert bit_utils.get_bit(0, 0) == 0
    assert bit_utils.get_bit(0, 63) == 0

    # Powers of two (including 2^0 and high bit positions)
    for exp in (0, 1, 2, 10, 31, 60, 100):
        p = 1 << exp
        assert bit_utils.is_power_of_two(p)
        assert bit_utils.count_set_bits(p) == 1
        assert bit_utils.lowest_set_bit(p) == p
        assert bit_utils.highest_set_bit(p) == p
        assert bit_utils.bit_length(p) == exp + 1
        assert bit_utils.get_bit(p, exp) == 1
        assert bit_utils.unset_bit(p, exp) == 0
        assert bit_utils.toggle_bit(p, exp) == 0

    # Boundary bit indices (0 and high bit positions)
    assert bit_utils.set_bit(0, 0) == 1
    assert bit_utils.set_bit(0, 64) == 1 << 64
    assert bit_utils.get_bit((1 << 64) | 1, 0) == 1
    assert bit_utils.get_bit((1 << 64) | 1, 64) == 1
    assert bit_utils.get_bit((1 << 64) | 1, 63) == 0
    assert bit_utils.toggle_bit(0, 64) == 1 << 64
    assert bit_utils.unset_bit((1 << 64) | 1, 64) == 1

    # Negative numbers
    for neg in (-1, -2, -4, -12, -(1 << 40)):
        assert not bit_utils.is_power_of_two(neg)
        assert bit_utils.count_set_bits(neg) == neg.bit_count()
        assert bit_utils.bit_length(neg) == neg.bit_length()
        assert bit_utils.lowest_set_bit(neg) == (neg & -neg)
        assert bit_utils.highest_set_bit(neg) == (1 << (abs(neg).bit_length() - 1))
        assert bit_utils.get_bit(-1, 0) == 1
        assert bit_utils.get_bit(-1, 60) == 1


def test_bit_utils_randomized() -> None:
    rng = random.Random(42)
    for _ in range(50):
        n = rng.randint(-(1 << 30), 1 << 30)
        idx = rng.randint(0, 40)
        assert bit_utils.count_set_bits(n) == n.bit_count()
        assert bit_utils.bit_length(n) == n.bit_length()
        assert bit_utils.is_power_of_two(n) == (n > 0 and n.bit_count() == 1)
        assert bit_utils.get_bit(n, idx) == ((n >> idx) & 1)
        assert bit_utils.get_bit(bit_utils.set_bit(n, idx), idx) == 1
        assert bit_utils.get_bit(bit_utils.unset_bit(n, idx), idx) == 0
        assert bit_utils.get_bit(bit_utils.toggle_bit(n, idx), idx) == (
            1 - bit_utils.get_bit(n, idx)
        )


# ---------------------------------------------------------------------------
# combinatorics
# ---------------------------------------------------------------------------


def test_combinatorics() -> None:
    mod = 10**9 + 7
    assert combinatorics.factorial(6) == 720
    assert combinatorics.nCr(10, 3) == 120
    assert combinatorics.nPr(5, 3) == 60
    assert combinatorics.mod_nCr(10, 3, mod) == 120
    assert combinatorics.mod_nCr(50, 25, mod) == math.comb(50, 25) % mod
    assert combinatorics.catalan_number(5) == 42
    assert combinatorics.mod_catalan_number(5, mod) == 42


def test_combinatorics_edge_cases() -> None:
    mod = 10**9 + 7

    # k == 0, k == n, k > n
    for n in (0, 1, 5, 12):
        assert combinatorics.nCr(n, 0) == math.comb(n, 0) == 1
        assert combinatorics.nCr(n, n) == math.comb(n, n) == 1
        assert combinatorics.nCr(n, n + 1) == math.comb(n, n + 1) == 0
        assert combinatorics.nPr(n, 0) == math.perm(n, 0) == 1
        assert combinatorics.nPr(n, n) == math.perm(n, n) == math.factorial(n)
        assert combinatorics.nPr(n, n + 1) == math.perm(n, n + 1) == 0
        assert combinatorics.mod_nCr(n, 0, mod) == 1
        assert combinatorics.mod_nCr(n, n, mod) == 1
        assert combinatorics.mod_nCr(n, n + 1, mod) == 0

    # Negative inputs
    assert combinatorics.nCr(5, -1) == 0
    assert combinatorics.nCr(-5, 2) == 0
    assert combinatorics.nCr(-5, -1) == 0
    assert combinatorics.nPr(5, -1) == 0
    assert combinatorics.nPr(-5, 2) == 0
    assert combinatorics.mod_nCr(5, -1, mod) == 0
    assert combinatorics.mod_nCr(-5, 2, mod) == 0

    with pytest.raises(ValueError):
        combinatorics.factorial(-1)
    with pytest.raises(ValueError):
        combinatorics.modfact(-1, mod)
    with pytest.raises(ValueError):
        combinatorics.catalan_number(-1)
    with pytest.raises(ValueError):
        combinatorics.mod_catalan_number(-1, mod)

    # mod == 1
    assert combinatorics.modfact(0, 1) == 0
    assert combinatorics.modfact(5, 1) == 0
    assert combinatorics.mod_nCr(5, 2, 1) == 0
    assert combinatorics.mod_catalan_number(5, 1) == 0

    # Factorial 0 and 1
    assert combinatorics.factorial(0) == math.factorial(0) == 1
    assert combinatorics.factorial(1) == math.factorial(1) == 1


def test_combinatorics_randomized() -> None:
    rng = random.Random(42)
    mod = 10**9 + 7
    for _ in range(40):
        n = rng.randint(0, 20)
        k = rng.randint(0, 25)
        assert combinatorics.factorial(n) == math.factorial(n)
        assert combinatorics.modfact(n, mod) == math.factorial(n) % mod
        assert combinatorics.nCr(n, k) == math.comb(n, k)
        assert combinatorics.nPr(n, k) == math.perm(n, k)
        assert combinatorics.mod_nCr(n, k, mod) == math.comb(n, k) % mod


# ---------------------------------------------------------------------------
# fast_mod_exp
# ---------------------------------------------------------------------------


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


def test_fast_mod_exp_edge_cases() -> None:
    # exp == 0 and mod == 1
    assert fast_mod_exp.fast_modular_exponentiation(0, 0, 1) == 0
    assert fast_mod_exp.fast_modular_exponentiation(5, 0, 1) == 0
    assert fast_mod_exp.fast_modular_exponentiation(5, 10, 1) == 0
    assert fast_mod_exp.fast_modular_exponentiation(0, 0, 7) == pow(0, 0, 7) == 1
    assert fast_mod_exp.fast_modular_exponentiation(0, 5, 7) == pow(0, 5, 7) == 0

    # Negative base
    assert fast_mod_exp.fast_modular_exponentiation(-2, 3, 7) == pow(-2, 3, 7)
    assert fast_mod_exp.fast_modular_exponentiation(-15, 0, 7) == pow(-15, 0, 7)

    # Large prime modulus
    large_prime = 2_147_483_647  # 2^31 - 1
    assert fast_mod_exp.fast_modular_exponentiation(123456789, 987654321, large_prime) == pow(
        123456789, 987654321, large_prime
    )

    # Invalid exponent / modulus
    with pytest.raises(ValueError):
        fast_mod_exp.fast_modular_exponentiation(2, -1, 7)
    with pytest.raises(ValueError):
        fast_mod_exp.fast_modular_exponentiation(2, 3, 0)

    # Primality & factorization edge cases
    for small in (-5, 0, 1, 4):
        assert not fast_mod_exp.is_prime(small)
        assert not fast_mod_exp.is_prime_fermat(small)
        assert not fast_mod_exp.miller_rabin(small)
    assert fast_mod_exp.is_prime(2)
    assert fast_mod_exp.is_prime_fermat(2)
    assert fast_mod_exp.is_prime_fermat(3)
    assert fast_mod_exp.miller_rabin(2)
    assert fast_mod_exp.miller_rabin(3)
    assert fast_mod_exp.sieve_of_eratosthenes(1) == []
    assert fast_mod_exp.sieve_of_eratosthenes(2) == [2]
    assert fast_mod_exp.prime_factors(0) == []
    assert fast_mod_exp.prime_factors(1) == []
    assert fast_mod_exp.prime_factors(-12) == []
    assert fast_mod_exp.prime_factors_count(360) == {2: 3, 3: 2, 5: 1}
    assert fast_mod_exp.prev_prime(2) is None
    assert fast_mod_exp.next_prime(2) == 3

    with pytest.raises(ValueError):
        fast_mod_exp.modular_inverse_fermat(3, 9)


def test_fast_mod_exp_randomized() -> None:
    rng = random.Random(42)
    for _ in range(100):
        base = rng.randint(-10_000, 10_000)
        exp = rng.randint(0, 10_000)
        mod = rng.randint(1, 10**9 + 7)
        assert fast_mod_exp.fast_modular_exponentiation(base, exp, mod) == pow(base, exp, mod)


# ---------------------------------------------------------------------------
# gcd_lcm
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("a,b", [(48, 18), (1071, 462), (17, 31), (0, 5)])
def test_gcd_lcm(a: int, b: int) -> None:
    assert gcd_lcm.gcd(a, b) == math.gcd(a, b)
    if a > 0 and b > 0:
        assert gcd_lcm.lcm(a, b) == math.lcm(a, b)
    g, x, y = gcd_lcm.extended_gcd(a, b)
    assert g == math.gcd(a, b)
    assert a * x + b * y == g


def test_gcd_lcm_edge_cases() -> None:
    # (0, 0) and zeros
    assert gcd_lcm.gcd(0, 0) == math.gcd(0, 0) == 0
    assert gcd_lcm.gcd_recursive(0, 0) == 0
    assert gcd_lcm.lcm(0, 0) == math.lcm(0, 0) == 0
    assert gcd_lcm.lcm(0, 5) == math.lcm(0, 5) == 0
    assert gcd_lcm.lcm(5, 0) == math.lcm(5, 0) == 0
    g, x, y = gcd_lcm.extended_gcd(0, 0)
    assert g == 0 and 0 * x + 0 * y == g

    # Negative inputs
    for a, b in [(-12, 18), (12, -18), (-12, -18), (0, -5), (-5, 0), (-17, 31)]:
        assert gcd_lcm.gcd(a, b) == math.gcd(a, b)
        assert gcd_lcm.gcd_recursive(a, b) == math.gcd(a, b)
        assert gcd_lcm.lcm(a, b) == math.lcm(a, b)
        g, x, y = gcd_lcm.extended_gcd(a, b)
        assert g == math.gcd(a, b)
        assert a * x + b * y == g

    # Multiple helpers
    assert gcd_lcm.gcd_multiple([]) == 0
    assert gcd_lcm.gcd_multiple([-12]) == 12
    assert gcd_lcm.gcd_multiple([-12, 18, -24]) == 6
    assert gcd_lcm.lcm_multiple([]) == 0
    assert gcd_lcm.lcm_multiple([-12]) == 12
    assert gcd_lcm.lcm_multiple([4, 0, 8]) == 0
    assert gcd_lcm.lcm_multiple([-4, 6, 8]) == math.lcm(-4, 6, 8) == 24

    # Modular inverse & exponentiation edge cases
    assert gcd_lcm.modular_inverse(-3, 11) == pow(-3, -1, 11)
    assert gcd_lcm.modular_inverse(6, 9) is None
    assert gcd_lcm.modular_exponentiation(5, 0, 1) == 0
    assert gcd_lcm.modular_exponentiation(-2, 5, 7) == pow(-2, 5, 7)
    assert gcd_lcm.is_coprime(-7, 13)
    assert not gcd_lcm.is_coprime(0, 5)


def test_gcd_lcm_randomized() -> None:
    rng = random.Random(42)
    for _ in range(100):
        a = rng.randint(-10_000, 10_000)
        b = rng.randint(-10_000, 10_000)
        assert gcd_lcm.gcd(a, b) == math.gcd(a, b)
        assert gcd_lcm.gcd_recursive(a, b) == math.gcd(a, b)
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
