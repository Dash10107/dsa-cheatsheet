# Utilities

This directory contains utility functions and helper modules that are commonly used across different algorithms and data structures.

## 📁 Files


### `gcd_lcm.py`
Contains functions for:
- **Greatest Common Divisor (GCD)**: Find GCD of two or more numbers
- **Least Common Multiple (LCM)**: Find LCM of two or more numbers
- **Extended Euclidean Algorithm**: Find GCD and coefficients
- **Modular Arithmetic**: Modular exponentiation and inverse

### `fast_mod_exp.py`
Contains functions for:
- **Fast Modular Exponentiation**: Efficiently compute a^b mod m
- **Modular Inverse**: Find modular multiplicative inverse
- **Prime Number Operations**: Check primality, generate primes
- **Number Theory Utilities**: Totient function, factorization

### `bit_utils.py`
Contains functions for:
- **Bit Manipulation**: Count set bits, check/set/unset/toggle bits, lowest/highest set bit, bit length, power of two checks

### `BitUtils.java`

Contains functions for:
- **Bit Manipulation (Java)**: Java port of `bit_utils.py` with submask iteration and Gosper's hack. Negative inputs use 64-bit two's-complement semantics (unlike the Python module's magnitude-based results), and submask enumeration is in decreasing unsigned order

### `combinatorics.py`
Contains functions for:
- **Combinatorics**: Factorial, nCr, nPr, modular nCr, binomial coefficients, Catalan numbers

---

## 🚀 Further Expansion Ideas

- **Array Utilities**: Rotate, reverse, prefix/suffix min/max, etc.
- **Matrix Utilities**: Transpose, rotate, identity, multiplication, power
- **String Utilities**: KMP prefix function, Z-algorithm, palindrome check, etc.
- **Geometry Basics**: Distance, orientation, area, convex hull stub
- **Randomized Utilities**: Random shuffle, Fisher-Yates, random int
- **Disjoint Set/Union-Find**: If not already in DSA core

Contributions and suggestions welcome to make this a complete DSA toolkit!

## 🎯 Common Use Cases

- **Cryptography**: RSA, Diffie-Hellman key exchange
- **Competitive Programming**: Fast computations with large numbers
- **Number Theory**: Prime factorization, modular arithmetic
- **Optimization**: Reduce time complexity of mathematical operations

## 💡 Key Insights

- Use modular arithmetic for large number computations
- Fast exponentiation reduces O(n) to O(log n)
- GCD/LCM are fundamental in many algorithms
- Consider overflow when working with large numbers

## 🚀 Practice Tips

1. Master basic number theory concepts
2. Practice with modular arithmetic
3. Learn to recognize when to use these utilities
4. Understand the mathematical principles
5. Practice with different number ranges

---

## ⚠️ Common Pitfalls

- **Modular inverse without checking coprimality:** `a` has an inverse modulo `m` only when `gcd(a, m) = 1`; check this first instead of assuming the extended Euclidean algorithm always yields an inverse.
- **Negative results from `%` and extended gcd:** In languages where `%` can return a negative remainder, normalize with `((x % m) + m) % m`; likewise, extended-gcd coefficients may be negative and need the same treatment.
- **Overflow before the modulo:** Multiplying two large residues can overflow fixed-width integers before `% m` is applied — use a wider type or reduce intermediate products.
- **Floating-point factorials / nCr:** Factorials grow extremely fast and floats lose integer precision; prefer exact integer arithmetic, and use modular inverses (with a prime modulus) for nCr under a modulus.
- **Bit tricks on signed / negative values:** Right-shifting or masking negative numbers behaves differently across languages; mask to the intended width (e.g. `x & 0xFFFFFFFF`) before counting bits.
- **Edge inputs:** Test `0`, `1`, negative values, and a modulus of `1` — gcd, primality, and modular helpers often break exactly there.
