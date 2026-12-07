"""
Modular Matrix Multiplication & Matrix Exponentiation toolkit.

Use for:
- Linear recurrences with N up to 10^18 (O(K^3 log N))
- Counting walks of exact length K in a directed graph (adjacency matrix^K)
- DP transitions with constant state dimension K <= 60
"""

from __future__ import annotations

MOD = 10**9 + 7
Matrix = list[list[int]]


def mat_mul(a: Matrix, b: Matrix, mod: int = MOD) -> Matrix:
    """Multiply matrices A (r x m) and B (m x c) modulo `mod`."""
    rows = len(a)
    inner = len(b)
    cols = len(b[0]) if b else 0
    res = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        ai = a[i]
        ri = res[i]
        for k in range(inner):
            aik = ai[k]
            if aik == 0:
                continue
            bk = b[k]
            for j in range(cols):
                ri[j] = (ri[j] + aik * bk[j]) % mod
    return res


def mat_pow(mat: Matrix, exp: int, mod: int = MOD) -> Matrix:
    """Compute square matrix `mat^exp % mod` in O(K^3 log exp)."""
    n = len(mat)
    res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    base = [[x % mod for x in row] for row in mat]
    while exp > 0:
        if exp & 1:
            res = mat_mul(res, base, mod)
        base = mat_mul(base, base, mod)
        exp >>= 1
    return res


def fibonacci_mod(n: int, mod: int = MOD) -> int:
    """Compute F(n) % mod in O(log n) with F(0)=0, F(1)=1."""
    if n <= 1:
        return n % mod
    trans = [[1, 1], [1, 0]]
    return mat_pow(trans, n - 1, mod)[0][0]


def linear_recurrence_nth(coeffs: list[int], initial: list[int], n: int, mod: int = MOD) -> int:
    """
    Compute a[n] % mod for recurrence:
        a[i] = sum(coeffs[j] * a[i - 1 - j] for j in range(k))
    given initial values [a[0], a[1], ..., a[k - 1]].
    """
    k = len(coeffs)
    if n < k:
        return initial[n] % mod
    trans = [[0] * k for _ in range(k)]
    trans[0] = [c % mod for c in coeffs]
    for i in range(1, k):
        trans[i][i - 1] = 1
    powered = mat_pow(trans, n - k + 1, mod)
    # State vector is [a[k-1], a[k-2], ..., a[0]]^T
    ans = 0
    for j in range(k):
        ans = (ans + powered[0][j] * initial[k - 1 - j]) % mod
    return ans


if __name__ == "__main__":
    assert fibonacci_mod(10) == 55
    # Tribonacci: T(n) = T(n-1) + T(n-2) + T(n-3), T=[0, 1, 1] -> T(6) = 13
    assert linear_recurrence_nth([1, 1, 1], [0, 1, 1], 6) == 13
    print("matrix_expo smoke test passed.")
