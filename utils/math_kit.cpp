#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

using namespace std;

constexpr long long MOD = 1'000'000'007LL;

long long modPow(long long base, long long exp, long long mod = MOD) {
    long long res = 1 % mod;
    base %= mod;
    while (exp > 0) {
        if (exp & 1) res = (res * base) % mod;
        base = (base * base) % mod;
        exp >>= 1;
    }
    return res;
}

// Linear Sieve + Smallest Prime Factor (SPF) for O(log x) factorization.
struct SieveSPF {
    vector<int> spf;
    vector<int> primes;

    explicit SieveSPF(int limit) : spf(limit + 1) {
        iota(spf.begin(), spf.end(), 0);
        for (int i = 2; i <= limit; ++i) {
            if (spf[i] == i) primes.push_back(i);
            for (int p : primes) {
                if (1LL * i * p > limit) break;
                spf[i * p] = p;
                if (i % p == 0) break;
            }
        }
    }

    vector<pair<int, int>> factorize(int x) const {
        vector<pair<int, int>> res;
        while (x > 1) {
            int p = spf[x], cnt = 0;
            while (x % p == 0) {
                x /= p;
                ++cnt;
            }
            res.emplace_back(p, cnt);
        }
        return res;
    }
};

// O(N) precomputed modular factorials -> O(1) nCr / nPr.
struct ModComb {
    long long mod;
    vector<long long> fact, invFact;

    explicit ModComb(int maxN, long long m = MOD) : mod(m), fact(maxN + 1, 1), invFact(maxN + 1, 1) {
        for (int i = 1; i <= maxN; ++i) fact[i] = fact[i - 1] * i % mod;
        invFact[maxN] = modPow(fact[maxN], mod - 2, mod);
        for (int i = maxN; i >= 1; --i) invFact[i - 1] = invFact[i] * i % mod;
    }

    long long nCr(int n, int r) const {
        if (r < 0 || r > n) return 0;
        return fact[n] * invFact[r] % mod * invFact[n - r] % mod;
    }
};

// Modular square matrix exponentiation O(K^3 log exp).
using Matrix = vector<vector<long long>>;

Matrix matMul(const Matrix& a, const Matrix& b, long long mod = MOD) {
    int r = static_cast<int>(a.size());
    int m = static_cast<int>(b.size());
    int c = static_cast<int>(b[0].size());
    Matrix res(r, vector<long long>(c, 0));
    for (int i = 0; i < r; ++i) {
        for (int k = 0; k < m; ++k) {
            if (a[i][k] == 0) continue;
            for (int j = 0; j < c; ++j) {
                res[i][j] = (res[i][j] + a[i][k] * b[k][j]) % mod;
            }
        }
    }
    return res;
}

Matrix matPow(Matrix base, long long exp, long long mod = MOD) {
    int n = static_cast<int>(base.size());
    Matrix res(n, vector<long long>(n, 0));
    for (int i = 0; i < n; ++i) res[i][i] = 1;
    while (exp > 0) {
        if (exp & 1) res = matMul(res, base, mod);
        base = matMul(base, base, mod);
        exp >>= 1;
    }
    return res;
}

// Exact integer 2D Point & Andrew's Monotone Chain Convex Hull.
struct Pt {
    long long x, y;
    auto operator<=>(const Pt&) const = default;
};

long long cross(const Pt& o, const Pt& a, const Pt& b) {
    return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x);
}

vector<Pt> convexHull(vector<Pt> pts) {
    sort(pts.begin(), pts.end());
    pts.erase(unique(pts.begin(), pts.end()), pts.end());
    if (pts.size() <= 1) return pts;
    vector<Pt> lower, upper;
    for (const auto& p : pts) {
        while (lower.size() >= 2 && cross(lower[lower.size() - 2], lower.back(), p) <= 0) {
            lower.pop_back();
        }
        lower.push_back(p);
    }
    for (int i = static_cast<int>(pts.size()) - 1; i >= 0; --i) {
        while (upper.size() >= 2 && cross(upper[upper.size() - 2], upper.back(), pts[i]) <= 0) {
            upper.pop_back();
        }
        upper.push_back(pts[i]);
    }
    lower.pop_back();
    upper.pop_back();
    lower.insert(lower.end(), upper.begin(), upper.end());
    return lower;
}

int main() {
    SieveSPF sieve(200);
    auto f = sieve.factorize(84);
    assert(f.size() == 3 && f[0].first == 2 && f[0].second == 2);

    ModComb comb(100);
    assert(comb.nCr(10, 3) == 120);

    Matrix fib = {{1, 1}, {1, 0}};
    assert(matPow(fib, 9)[0][0] == 55); // F(10) = 55

    auto hull = convexHull({{0, 0}, {2, 0}, {2, 2}, {0, 2}, {1, 1}});
    assert(hull.size() == 4);

    cout << "math_kit C++20 smoke test passed.\n";
    return 0;
}
