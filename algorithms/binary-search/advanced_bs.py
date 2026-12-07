"""
Advanced Binary Search & Ternary Search templates (CF EDU / Contest Battle-Tested).

Includes:
- `first_true(lo, hi, pred)`: smallest x in [lo, hi] where pred(x) is True (or hi + 1)
- `last_true(lo, hi, pred)`: largest x in [lo, hi] where pred(x) is True (or lo - 1)
- `real_binary_search`: fixed-iteration floating-point BS (immune to eps infinite loops)
- `ternary_search_int` & `ternary_search_real`: optimum of unimodal functions
"""

from __future__ import annotations

from collections.abc import Callable


def first_true(lo: int, hi: int, predicate: Callable[[int], bool]) -> int:
    """
    Find the smallest integer x in inclusive [lo, hi] with `predicate(x) == True`.
    Assumes monotonicity: False, False, ..., False, True, True, ...
    Returns `hi + 1` if no x in [lo, hi] satisfies `predicate`.
    """
    ans = hi + 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if predicate(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


def last_true(lo: int, hi: int, predicate: Callable[[int], bool]) -> int:
    """
    Find the largest integer x in inclusive [lo, hi] with `predicate(x) == True`.
    Assumes monotonicity: True, True, ..., True, False, False, ...
    Returns `lo - 1` if no x in [lo, hi] satisfies `predicate`.
    """
    ans = lo - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if predicate(mid):
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


def real_binary_search(
    lo: float,
    hi: float,
    predicate: Callable[[float], bool],
    find_first_true: bool = True,
    iterations: int = 100,
) -> float:
    """
    Fixed-iteration floating-point binary search on [lo, hi].
    100 iterations shrinks the interval by 2^-100 (~7.8e-31) without risking float ULP infinite loops.
    """
    for _ in range(iterations):
        mid = (lo + hi) * 0.5
        if predicate(mid):
            if find_first_true:
                hi = mid
            else:
                lo = mid
        else:
            if find_first_true:
                lo = mid
            else:
                hi = mid
    return hi if find_first_true else lo


def ternary_search_int_min(lo: int, hi: int, fn: Callable[[int], int]) -> int:
    """
    Return integer x in [lo, hi] minimizing a discrete unimodal (convex) function `fn`.
    Uses binary search on the finite difference fn(mid) <= fn(mid + 1).
    """
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if fn(mid) <= fn(mid + 1):
            hi = mid
        else:
            lo = mid + 1
    return lo


def ternary_search_real_min(
    lo: float, hi: float, fn: Callable[[float], float], iterations: int = 100
) -> float:
    """
    Return x in [lo, hi] minimizing a continuous unimodal function `fn`.
    Note: near a smooth minimum in IEEE-754 float64, accuracy floors near sqrt(eps) ~= 1e-8.
    """
    for _ in range(iterations):
        m1 = lo + (hi - lo) / 3.0
        m2 = hi - (hi - lo) / 3.0
        if fn(m1) <= fn(m2):
            hi = m2
        else:
            lo = m1
    return (lo + hi) * 0.5


if __name__ == "__main__":
    assert first_true(0, 100, lambda x: x * x >= 50) == 8
    assert last_true(0, 100, lambda x: x * x <= 50) == 7
    root = real_binary_search(0.0, 10.0, lambda x: x * x >= 2.0)
    assert abs(root - 2.0**0.5) < 1e-12
    assert ternary_search_int_min(-50, 50, lambda x: (x - 7) ** 2 + 3) == 7
    print("Advanced binary search smoke test passed.")
