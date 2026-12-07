#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using namespace std;

// 0-indexed externally, 1-indexed internally.
// O(n) build, O(log n) point add, range sum, and binary-lifting lower_bound.
class FenwickTree {
    int n_ = 0;
    vector<long long> tree_;

public:
    explicit FenwickTree(int n = 0) : n_(n), tree_(n + 1, 0) {}

    explicit FenwickTree(const vector<long long>& arr)
        : n_(static_cast<int>(arr.size())), tree_(n_ + 1, 0) {
        for (int i = 1; i <= n_; ++i) {
            tree_[i] += arr[i - 1];
            int parent = i + (i & -i);
            if (parent <= n_) tree_[parent] += tree_[i];
        }
    }

    void add(int idx, long long delta) {
        for (int i = idx + 1; i <= n_; i += i & -i) {
            tree_[i] += delta;
        }
    }

    long long prefixSum(int idx) const {
        if (idx < 0) return 0;
        long long res = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) {
            res += tree_[i];
        }
        return res;
    }

    long long rangeSum(int l, int r) const {
        if (l > r) return 0;
        return prefixSum(r) - prefixSum(l - 1);
    }

    // Smallest 0-based index i with prefixSum(i) >= target (requires non-negative entries).
    // Returns n_ if total sum < target.
    int lowerBound(long long target) const {
        if (target <= 0) return 0;
        int pos = 0;
        long long acc = 0;
        int step = (n_ > 0) ? (1 << (static_cast<int>(bit_width(static_cast<unsigned>(n_))) - 1)) : 0;
        for (; step > 0; step >>= 1) {
            int nxt = pos + step;
            if (nxt <= n_ && acc + tree_[nxt] < target) {
                acc += tree_[nxt];
                pos = nxt;
            }
        }
        return pos;
    }
};

// Dual-BIT: O(log n) rangeAdd and O(log n) rangeSum on 0-based inclusive [l, r].
class RangeFenwick {
    int n_ = 0;
    vector<long long> t1_, t2_;

    void addInternal(int idx, long long v1, long long v2) {
        for (; idx <= n_; idx += idx & -idx) {
            t1_[idx] += v1;
            t2_[idx] += v2;
        }
    }

public:
    explicit RangeFenwick(int n = 0) : n_(n), t1_(n + 2, 0), t2_(n + 2, 0) {}

    void rangeAdd(int l, int r, long long val) {
        if (l > r) return;
        int L = l + 1, R = r + 1;
        addInternal(L, val, val * (L - 1));
        addInternal(R + 1, -val, -val * R);
    }

    void pointAdd(int idx, long long val) { rangeAdd(idx, idx, val); }

    long long prefixSum(int idx) const {
        if (idx < 0) return 0;
        int k = idx + 1;
        long long s1 = 0, s2 = 0;
        for (int i = k; i > 0; i -= i & -i) {
            s1 += t1_[i];
            s2 += t2_[i];
        }
        return s1 * k - s2;
    }

    long long rangeSum(int l, int r) const {
        if (l > r) return 0;
        return prefixSum(r) - prefixSum(l - 1);
    }
};

// 0-indexed XOR Fenwick Tree (point XOR + range XOR, or range XOR + point query).
class XorFenwick {
    int n_ = 0;
    vector<uint64_t> tree_;

public:
    explicit XorFenwick(int n = 0) : n_(n), tree_(n + 2, 0) {}

    void xorAt(int idx, uint64_t val) {
        for (int i = idx + 1; i <= n_; i += i & -i) {
            tree_[i] ^= val;
        }
    }

    void rangeXor(int l, int r, uint64_t val) {
        if (l > r) return;
        xorAt(l, val);
        if (r + 1 < n_) xorAt(r + 1, val);
    }

    uint64_t prefixXor(int idx) const {
        if (idx < 0) return 0;
        uint64_t res = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) {
            res ^= tree_[i];
        }
        return res;
    }

    uint64_t rangeXorQuery(int l, int r) const {
        if (l > r) return 0;
        return prefixXor(r) ^ prefixXor(l - 1);
    }
};

int main() {
    FenwickTree bit({1, 2, 3, 4, 5});
    assert(bit.rangeSum(1, 3) == 9);
    assert(bit.lowerBound(6) == 2);
    assert(bit.lowerBound(16) == 5);
    bit.add(2, 10);
    assert(bit.rangeSum(0, 4) == 25);

    RangeFenwick rbit(6);
    rbit.rangeAdd(1, 4, 3);
    rbit.rangeAdd(2, 5, -1);
    assert(rbit.rangeSum(0, 5) == 8);
    assert(rbit.rangeSum(2, 4) == 6);

    XorFenwick xbit(5);
    xbit.rangeXor(1, 3, 7);
    assert(xbit.prefixXor(0) == 0);
    assert(xbit.prefixXor(2) == 7);
    assert(xbit.prefixXor(4) == 0);

    cout << "FenwickTree suite C++20 smoke test passed.\n";
    return 0;
}
