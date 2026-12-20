# Modular Arithmetic & Integer Overflow

Most Wrong Answers on "print the answer modulo $10^9 + 7$" problems come from
three places: negative remainders in C++/Java, 32-bit overflow while
multiplying, and trying to divide under a modulus. This cheatsheet covers the
safe patterns in Python, C++20, and Java.

## The rules that always hold

For any integers `a`, `b` and modulus `MOD > 0`:

- `(a + b) % MOD == ((a % MOD) + (b % MOD)) % MOD`
- `(a - b) % MOD == ((a % MOD) - (b % MOD)) % MOD`
- `(a * b) % MOD == ((a % MOD) * (b % MOD)) % MOD`
- Division is **not** in this list: `(a / b) % MOD` needs a modular inverse
  (see below), never integer division first.

Take the modulus after every operation instead of once at the end, so
intermediate values stay small.

## Safe add, subtract, multiply

Python integers never overflow and `%` always returns a non-negative result
for a positive modulus, so the plain forms are already safe:

```python
MOD = 10**9 + 7

add = (a + b) % MOD
sub = (a - b) % MOD          # already in [0, MOD)
mul = (a * b) % MOD
```

In C++ and Java, `%` keeps the sign of the dividend, so `(a - b) % MOD` can be
negative, and `a * b` overflows a 32-bit `int` long before the modulus is
taken. Widen to 64-bit **before** multiplying:

```cpp
// C++20
const long long MOD = 1'000'000'007LL;

long long add = (a + b) % MOD;
long long sub = ((a - b) % MOD + MOD) % MOD;  // force into [0, MOD)
long long mul = (1LL * a * b) % MOD;          // 1LL widens before the multiply
```

```java
// Java
final long MOD = 1_000_000_007L;

long add = (a + b) % MOD;
long sub = ((a - b) % MOD + MOD) % MOD;
long mul = (a * b) % MOD;  // a and b must be long, not int
```

The `1LL *` in C++ is the whole trick: `a * b % MOD` with `int a, b` computes
the product in 32 bits first and only then widens, which is already wrong.

## Binary exponentiation

Computing `a^b % MOD` by repeated multiplication is `O(b)`; binary
exponentiation is `O(log b)` and never lets intermediates exceed `MOD^2`:

```python
def modpow(a, b, mod=MOD):
    result = 1 % mod
    a %= mod
    while b:
        if b & 1:
            result = result * a % mod
        a = a * a % mod
        b >>= 1
    return result
```

Python's built-in three-argument `pow(a, b, MOD)` does exactly this in C and
should be preferred in contest code. In C++/Java the same loop works with
`long long`/`long` intermediates, since `(MOD - 1) * (MOD - 1)` fits in 64
bits for both common moduli.

## Modular inverse and division

To compute `a / b mod MOD`, multiply by the modular inverse of `b`: the value
`b^-1` with `b * b^-1 % MOD == 1`. It exists iff `gcd(b, MOD) == 1`.

When `MOD` is prime (both $10^9 + 7$ and $998244353$ are) and `b` is not a
multiple of `MOD`, Fermat's Little Theorem gives `b^(MOD-2) % MOD`:

```python
inv_b = pow(b, MOD - 2, MOD)       # Fermat, prime MOD only
answer = a * inv_b % MOD           # this is a / b under the modulus
```

```cpp
long long modpow(long long a, long long b) {
    long long r = 1;
    while (b) {
        if (b & 1) r = r * a % MOD;
        a = a * a % MOD;
        b >>= 1;
    }
    return r;
}
long long inv_b = modpow(b, MOD - 2);
long long answer = a * inv_b % MOD;
```

Java is identical with `long`. For a non-prime modulus, use the extended
Euclidean algorithm instead; Python 3.8+ also accepts `pow(b, -1, MOD)`.

Watch out: precomputing factorials for combinations needs the inverse of
`fact[n]` once (`pow(fact[n], MOD - 2, MOD)`), then multiply downwards —
don't invert every factorial separately.

## Overflow traps beyond modular arithmetic

| Trap | Why it bites | Fix |
| --- | --- | --- |
| `int` prefix sums | `n = 10^5` values of `10^9` sum to `10^14` | `long long` / `long` accumulator |
| `a * b` in `int` | overflows at about `4.6 * 10^4` squared | cast first: `1LL * a * b` |
| `(lo + hi) / 2` | sum overflows near `INT_MAX` | `lo + (hi - lo) / 2` |
| `1 << k` for `k >= 31` | 32-bit shift, undefined/wrong | `1LL << k` |
| `abs(INT_MIN)` | result does not fit in `int` | widen before `abs` |
| Answer fits `int`, intermediates don't | e.g. `n * (n - 1) / 2` | do the whole computation in 64-bit |

Rules of thumb:

- Default to `long long` (C++) / `long` (Java) for sums, products, and
  distances; use `int` only for indices and counts you have bounded.
- A 32-bit `int` holds about $2.1 \times 10^9$; a 64-bit `long long` about
  $9.2 \times 10^{18}$. If a product of two constraint-sized numbers can pass
  the first bound, widen.
- Python never overflows, but huge integers get slow: still take the modulus
  at every step so numbers stay contest-sized.

## Quick checklist

- [ ] Modulus taken after every add/subtract/multiply, not just at the end
- [ ] Subtraction normalized with `((a - b) % MOD + MOD) % MOD` in C++/Java
- [ ] Multiplication widened to 64-bit before multiplying
- [ ] Division replaced by a modular inverse (prime `MOD` checked)
- [ ] Prefix sums and accumulators in 64-bit
