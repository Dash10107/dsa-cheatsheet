#include <algorithm>
#include <bit>
#include <cassert>
#include <cstddef>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;

// Generic C++20 Sparse Table over 0-indexed inclusive intervals [l, r].
// O(n log n) build, O(1) query for idempotent associative operations.
template <typename T, typename Op>
class SparseTable {
    int n_ = 0;
    Op op_;
    vector<vector<T>> st_;

public:
    SparseTable() = default;

    SparseTable(const vector<T>& arr, Op op) : n_(static_cast<int>(arr.size())), op_(op) {
        if (n_ == 0) return;
        int levels = static_cast<int>(bit_width(static_cast<unsigned>(n_)));
        st_.resize(levels);
        st_[0] = arr;
        for (int k = 1; k < levels; ++k) {
            int half = 1 << (k - 1);
            int limit = n_ - (1 << k) + 1;
            st_[k].resize(limit);
            for (int i = 0; i < limit; ++i) {
                st_[k][i] = op_(st_[k - 1][i], st_[k - 1][i + half]);
            }
        }
    }

    // O(1) query for idempotent ops (min, max, gcd, &, |) on inclusive [l, r].
    T query(int l, int r) const {
        assert(0 <= l && l <= r && r < n_);
        unsigned len = static_cast<unsigned>(r - l + 1);
        int k = static_cast<int>(bit_width(len)) - 1;
        return op_(st_[k][l], st_[k][r - (1 << k) + 1]);
    }

    // O(log n) non-overlapping query for general associative ops (sum, xor, ...).
    T queryAssociative(int l, int r, T identity) const {
        assert(0 <= l && l <= r && r < n_);
        T res = identity;
        int len = r - l + 1;
        int pos = l;
        for (int k = static_cast<int>(st_.size()) - 1; k >= 0; --k) {
            if (len & (1 << k)) {
                res = op_(res, st_[k][pos]);
                pos += (1 << k);
            }
        }
        return res;
    }
};

int main() {
    vector<int> nums = {4, 2, 3, 7, 1, 5, 3, 3, 9, 6, 7, -1, 4};
    SparseTable stMin(nums, [](int a, int b) { return min(a, b); });
    SparseTable stMax(nums, [](int a, int b) { return max(a, b); });

    assert(stMin.query(0, 4) == 1);
    assert(stMin.query(5, 10) == 3);
    assert(stMin.query(11, 11) == -1);
    assert(stMax.query(0, 4) == 7);
    assert(stMax.query(5, 12) == 9);

    vector<int> g = {12, 18, 24, 30, 45};
    SparseTable stGcd(g, [](int a, int b) { return std::gcd(a, b); });
    assert(stGcd.query(0, 3) == 6);
    assert(stGcd.query(2, 4) == 3);

    SparseTable stSum(nums, [](int a, int b) { return a + b; });
    assert(stSum.queryAssociative(0, 4, 0) == 17);

    cout << "SparseTable C++20 smoke test passed.\n";
    return 0;
}
