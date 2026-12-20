"""
Contest-grade Number Theory & Modular Combinatorics toolkit.

Includes:
- `SieveSPF`: O(N) linear sieve computing primes, smallest prime factor (SPF), and O(log x) factorization
- `ModComb`: O(N) factorial & inverse-factorial precomputation with O(1) nCr, nPr, stars-and-bars, Catalan
- `extended_gcd` & `crt_general`: Chinese Remainder Theorem supporting non-coprime moduli
"""

from __future__ import annotations

MOD = 10**9 + 7


class SieveSPF:
    """Linear Sieve with Smallest Prime Factor (SPF) for O(log x) factorization up to `limit`."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        spf = list(range(limit + 1))
        primes: list[int] = []
        for i in range(2, limit + 1):
            if spf[i] == i:
                primes.append(i)
            for p in primes:
                prod = i * p
                if prod > limit:
                    break
                spf[prod] = p
                if i % p == 0:
                    break
        self.spf = spf
        self.primes = primes

    def is_prime(self, x: int) -> bool:
        return 2 <= x <= self.limit and self.spf[x] == x

    def factorize(self, x: int) -> list[tuple[int, int]]:
        """Return prime factorization [(p, exponent), ...] in O(log x)."""
        if x <= 1:
            return []
        factors: list[tuple[int, int]] = []
        spf = self.spf
        while x > 1:
            p = spf[x]
            cnt = 0
            while x % p == 0:
                x //= p
                cnt += 1
            factors.append((p, cnt))
        return factors

    def divisors(self, x: int) -> list[int]:
        """Return all positive divisors of `x`."""
        divs = [1]
        for p, e in self.factorize(x):
            cur_len = len(divs)
            mult = 1
            for _ in range(e):
                mult *= p
                for i in range(cur_len):
                    divs.append(divs[i] * mult)
        return divs


class ModComb:
    """O(N) precomputation, O(1) modular combinatorics under prime modulus `mod`."""

    def __init__(self, max_n: int, mod: int = MOD) -> None:
        self.max_n = max_n
        self.mod = mod
        fact = [1] * (max_n + 1)
        for i in range(1, max_n + 1):
            fact[i] = fact[i - 1] * i % mod
        inv_fact = [1] * (max_n + 1)
        inv_fact[max_n] = pow(fact[max_n], mod - 2, mod)
        for i in range(max_n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % mod
        self.fact = fact
        self.inv_fact = inv_fact

    def ncr(self, n: int, r: int) -> int:
        if r < 0 or r > n or n < 0:
            return 0
        return self.fact[n] * self.inv_fact[r] % self.mod * self.inv_fact[n - r] % self.mod

    def npr(self, n: int, r: int) -> int:
        if r < 0 or r > n or n < 0:
            return 0
        return self.fact[n] * self.inv_fact[n - r] % self.mod

    def stars_and_bars(self, n: int, k: int) -> int:
        """Number of non-negative integer solutions to x_1 + ... + x_k = n."""
        if k <= 0:
            return 1 if (n == 0 and k == 0) else 0
        return self.ncr(n + k - 1, k - 1)

    def catalan(self, n: int) -> int:
        if n < 0:
            return 0
        return (self.ncr(2 * n, n) - self.ncr(2 * n, n - 1)) % self.mod


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) such that a*x + b*y == g == gcd(a, b)."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def crt_general(remainders: list[int], moduli: list[int]) -> tuple[int, int] | None:
    """
    Solve x ≡ remainders[i] (mod moduli[i]) for possibly non-coprime moduli.
    Returns (x, lcm_mod) with 0 <= x < lcm_mod, or None if no solution exists.
    """
    if not remainders:
        return 0, 1
    r0 = remainders[0] % moduli[0]
    m0 = moduli[0]
    for r1, m1 in zip(remainders[1:], moduli[1:], strict=True):
        r1 %= m1
        g, p, _ = extended_gcd(m0, m1)
        if (r1 - r0) % g != 0:
            return None
        lcm = m0 // g * m1
        step = ((r1 - r0) // g * p) % (m1 // g)
        r0 = (r0 + m0 * step) % lcm
        m0 = lcm
    return r0, m0


if __name__ == "__main__":
    sieve = SieveSPF(100)
    assert sieve.factorize(84) == [(2, 2), (3, 1), (7, 1)]
    comb = ModComb(100)
    assert comb.ncr(10, 3) == 120
    assert crt_general([2, 3, 2], [3, 5, 7]) == (23, 105)
    print("number_theory smoke test passed.")
