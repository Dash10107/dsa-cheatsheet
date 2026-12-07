#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

using namespace std;

// Coordinate Compression: maps arbitrary values (up to +/-10^18) into dense 0..U-1 IDs.
// Essential before using a Fenwick Tree or Segment Tree on large value ranges.
template <typename T>
class CoordinateCompressor {
    vector<T> vals_;

public:
    explicit CoordinateCompressor(vector<T> values) : vals_(std::move(values)) {
        sort(vals_.begin(), vals_.end());
        vals_.erase(unique(vals_.begin(), vals_.end()), vals_.end());
    }

    int size() const { return static_cast<int>(vals_.size()); }

    // 0-based compressed rank (smallest index with vals_[i] >= x).
    int lowerBound(const T& x) const {
        return static_cast<int>(lower_bound(vals_.begin(), vals_.end(), x) - vals_.begin());
    }

    // Number of unique elements <= x.
    int upperBound(const T& x) const {
        return static_cast<int>(upper_bound(vals_.begin(), vals_.end(), x) - vals_.begin());
    }

    const T& original(int id) const { return vals_[id]; }
};

int main() {
    CoordinateCompressor<long long> cc({1'000'000'000LL, -5, 42, 1'000'000'000LL, 0});
    assert(cc.size() == 4);
    assert(cc.lowerBound(-5) == 0);
    assert(cc.lowerBound(0) == 1);
    assert(cc.lowerBound(42) == 2);
    assert(cc.lowerBound(1'000'000'000LL) == 3);
    assert(cc.original(2) == 42);
    cout << "CoordinateCompressor C++20 smoke test passed.\n";
    return 0;
}
