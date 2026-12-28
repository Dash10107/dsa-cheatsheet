# String Hashing & Anti-Hash Collision Avoidance Guide


Polynomial rolling hashes let you compare substrings and compute longest common prefixes in $O(1)$ after $O(n)$ preprocessing. In competitive programming—especially on Codeforces—single-modulus fixed-base rolling hashes are routinely broken by adversarial tests.

## Polynomial Rolling Hash Formulas

For a 0-indexed string `s` of length `n`, base `B`, and modulus `M`:

* **Prefix hash:** $H[i] = (H[i-1] \cdot B + \text{val}(s[i])) \bmod M$, with $H[0] = 0$
* **Powers:** $P[i] = B^i \bmod M$, with $P[0] = 1$
* **Substring hash for `[l, r)`** (length $L = r - l$):
  $$\text{hash}(l, r) = (H[r] - H[l] \cdot P[L]) \bmod M$$

In modular arithmetic, normalize subtraction before taking `% M` so negative remainders do not leak into comparisons.

## Birthday-Paradox Collision Math

With a modulus $M$, two independent strings collide with probability roughly $1/M$. Across $k$ distinct hashes (roughly $\binom{k}{2} \approx k^2/2$ pairs), the probability of at least one collision is approximately:

$$P(\text{collision}) \approx 1 - \exp\!\left(-\frac{k^2}{2M}\right)$$

For $M = 10^9 + 7$, $\sqrt{M} \approx 3.16 \times 10^4$. Once you compare $10^5$–$10^6$ substrings or hashes, accidental collisions become realistic—and with a fixed base `B`, attackers can also construct explicit anti-hash pairs.

## Anti-Collision Practices

* **Double hashing:** Maintain two independent `(B, M)` pairs (for example two large primes) and compare both hash tuples.
* **Randomized bases:** Pick `B` at runtime from a seeded PRNG (`std::mt19937_64`, `random.randrange`, `ThreadLocalRandom`) rather than hardcoding a constant.
* **Be careful with $2^{64}$:** Unsigned 64-bit overflow is fast, but single-mod $2^{64}$ hashes have known constructive attacks; prefer prime moduli or double hashing when time limits allow.

## Short Code Snippets

### C++ (Double Rolling Hash, Randomized Base)

```cpp
#include <chrono>
#include <cstdint>
#include <random>
#include <string>
#include <utility>
#include <vector>

struct DoubleHash {
    static constexpr uint64_t MOD1 = 1000000007ULL;
    static constexpr uint64_t MOD2 = 1000000009ULL;
    uint64_t base;
    std::vector<uint64_t> p1, p2, h1, h2;

    explicit DoubleHash(const std::string& s) {
        uint64_t seed = static_cast<uint64_t>(
            std::chrono::steady_clock::now().time_since_epoch().count());
        std::mt19937_64 rng(seed);
        base = 911382323ULL + (rng() % 1000000ULL);
        int n = static_cast<int>(s.size());
        p1.assign(n + 1, 1);
        p2.assign(n + 1, 1);
        h1.assign(n + 1, 0);
        h2.assign(n + 1, 0);
        for (int i = 0; i < n; ++i) {
            uint64_t c = static_cast<unsigned char>(s[i]) + 1;
            p1[i + 1] = (p1[i] * base) % MOD1;
            p2[i + 1] = (p2[i] * base) % MOD2;
            h1[i + 1] = (h1[i] * base + c) % MOD1;
            h2[i + 1] = (h2[i] * base + c) % MOD2;
        }
    }

    std::pair<uint64_t, uint64_t> get(int l, int r) const {
        int len = r - l;
        uint64_t x1 = (h1[r] + MOD1 - (h1[l] * p1[len]) % MOD1) % MOD1;
        uint64_t x2 = (h2[r] + MOD2 - (h2[l] * p2[len]) % MOD2) % MOD2;
        return {x1, x2};
    }
};
```

### Python (Randomized Base Rolling Hash)

```python
import random

MOD = 1_000_000_007
BASE = random.randrange(911_382_323, 972_663_749)

def build_hash(s: str):
    n = len(s)
    pref = [0] * (n + 1)
    pw = [1] * (n + 1)
    for i, ch in enumerate(s):
        pw[i + 1] = (pw[i] * BASE) % MOD
        pref[i + 1] = (pref[i] * BASE + ord(ch) + 1) % MOD
    return pref, pw

def substr_hash(pref, pw, l: int, r: int) -> int:
    return (pref[r] - pref[l] * pw[r - l]) % MOD
```

### Java (Randomized Base Rolling Hash)

```java
import java.util.concurrent.ThreadLocalRandom;

final class RollingHash {
    private static final long MOD = 1_000_000_007L;
    private final long base = ThreadLocalRandom.current().nextLong(131L, 1_000_000L) | 1L;
    private final long[] pref;
    private final long[] pow;

    RollingHash(String s) {
        int n = s.length();
        pref = new long[n + 1];
        pow = new long[n + 1];
        pow[0] = 1;
        for (int i = 0; i < n; i++) {
            pow[i + 1] = (pow[i] * base) % MOD;
            pref[i + 1] = (pref[i] * base + (s.charAt(i) + 1)) % MOD;
        }
    }

    long get(int l, int r) {
        long res = (pref[r] - (pref[l] * pow[r - l]) % MOD) % MOD;
        return res < 0 ? res + MOD : res;
    }
}
```

## Related Templates

- [String Algorithms (KMP, Z-Algorithm, Rabin-Karp, Rolling Hash)](../../algorithms/string-algorithms/README.md)
