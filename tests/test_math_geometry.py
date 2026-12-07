"""Unit tests for expanded math, matrix exponentiation, and 2D geometry utilities."""

from __future__ import annotations

import math

from tests._loader import load_module

nt = load_module("utils/number_theory.py")
mx = load_module("utils/matrix_expo.py")
geo = load_module("utils/geometry.py")


def test_sieve_spf_and_divisors() -> None:
    sieve = nt.SieveSPF(200)
    assert sieve.is_prime(199)
    assert not sieve.is_prime(1)
    assert not sieve.is_prime(121)
    assert sieve.factorize(180) == [(2, 2), (3, 2), (5, 1)]
    assert sorted(sieve.divisors(36)) == [1, 2, 3, 4, 6, 9, 12, 18, 36]


def test_mod_comb_and_general_crt() -> None:
    mod = 10**9 + 7
    comb = nt.ModComb(200, mod)
    for n in (0, 5, 25, 100):
        for r in range(0, min(n + 1, 12)):
            assert comb.ncr(n, r) == math.comb(n, r) % mod
    assert comb.ncr(5, 6) == 0
    assert comb.stars_and_bars(5, 3) == math.comb(7, 2)
    assert comb.catalan(6) == 132

    # Non-coprime solvable system: x ≡ 1 (mod 4), x ≡ 3 (mod 6) -> x ≡ 9 (mod 12)
    assert nt.crt_general([1, 3], [4, 6]) == (9, 12)
    # Contradictory system: x ≡ 1 (mod 4), x ≡ 2 (mod 6) -> None
    assert nt.crt_general([1, 2], [4, 6]) is None


def test_matrix_exponentiation() -> None:
    mod = 10**9 + 7
    a, b = 0, 1
    for i in range(25):
        assert mx.fibonacci_mod(i, mod) == a
        a, b = b, (a + b) % mod
    # Tribonacci T(n) = T(n-1) + T(n-2) + T(n-3)
    trib = [0, 1, 1]
    for _ in range(20):
        trib.append((trib[-1] + trib[-2] + trib[-3]) % mod)
    for idx, expected in enumerate(trib):
        assert mx.linear_recurrence_nth([1, 1, 1], [0, 1, 1], idx, mod) == expected


def test_geometry_primitives_and_convex_hull() -> None:
    assert geo.segments_intersect((0, 0), (4, 4), (0, 4), (4, 0))
    assert geo.segments_intersect((0, 0), (2, 0), (2, 0), (4, 0))  # endpoint touch
    assert geo.segments_intersect((0, 0), (4, 0), (2, 0), (6, 0))  # collinear overlap
    assert not geo.segments_intersect((0, 0), (1, 0), (2, 0), (3, 0))
    assert not geo.segments_intersect((0, 0), (2, 0), (0, 1), (2, 1))

    pts = [(0, 0), (3, 0), (3, 3), (0, 3), (1, 1), (2, 1), (1, 0), (3, 2)]
    hull = geo.convex_hull(pts)
    assert hull == [(0, 0), (3, 0), (3, 3), (0, 3)]
    assert geo.polygon_area_2x(hull) == 18
