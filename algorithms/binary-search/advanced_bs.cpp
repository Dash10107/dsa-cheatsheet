#include <cassert>
#include <cmath>
#include <iostream>

using namespace std;

// Smallest x in [lo, hi] where pred(x) is true (returns hi + 1 if none).
template <typename Pred>
long long firstTrue(long long lo, long long hi, Pred pred) {
    long long ans = hi + 1;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        if (pred(mid)) {
            ans = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    return ans;
}

// Largest x in [lo, hi] where pred(x) is true (returns lo - 1 if none).
template <typename Pred>
long long lastTrue(long long lo, long long hi, Pred pred) {
    long long ans = lo - 1;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        if (pred(mid)) {
            ans = mid;
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    return ans;
}

// Fixed-iteration floating-point binary search (immune to ULP infinite loops).
template <typename Pred>
double realBinarySearch(double lo, double hi, Pred pred, bool findFirstTrue = true, int iters = 100) {
    for (int i = 0; i < iters; ++i) {
        double mid = (lo + hi) * 0.5;
        if (pred(mid)) {
            if (findFirstTrue) hi = mid;
            else lo = mid;
        } else {
            if (findFirstTrue) lo = mid;
            else hi = mid;
        }
    }
    return findFirstTrue ? hi : lo;
}

// Minimizer of a discrete unimodal function on [lo, hi].
template <typename Fn>
long long ternarySearchIntMin(long long lo, long long hi, Fn fn) {
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (fn(mid) <= fn(mid + 1)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}

int main() {
    assert(firstTrue(0, 100, [](long long x) { return x * x >= 50; }) == 8);
    assert(lastTrue(0, 100, [](long long x) { return x * x <= 50; }) == 7);
    double r = realBinarySearch(0.0, 10.0, [](double x) { return x * x >= 2.0; });
    assert(fabs(r - sqrt(2.0)) < 1e-12);
    assert(ternarySearchIntMin(-50, 50, [](long long x) { return (x - 7) * (x - 7) + 3; }) == 7);
    cout << "Advanced binary search C++20 smoke test passed.\n";
    return 0;
}
