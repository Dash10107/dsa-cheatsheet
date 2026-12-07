#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

#if defined(__GNUC__) && !defined(__clang__)
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#define HAS_PBDS 1
#else
#define HAS_PBDS 0
#endif

using namespace std;

// Order-statistic multiset: uses O(log N) GNU PBDS red-black tree on GCC,
// with a portable sorted-vector fallback on Clang/MSVC so code always compiles.
template <typename T>
class OrderedMultiset {
#if HAS_PBDS
    using Tree = __gnu_pbds::tree<
        pair<T, int>,
        __gnu_pbds::null_type,
        less<pair<T, int>>,
        __gnu_pbds::rb_tree_tag,
        __gnu_pbds::tree_order_statistics_node_update>;
    Tree tree_;
    int uid_ = 0;

public:
    void insert(const T& x) { tree_.insert({x, uid_++}); }

    bool eraseOne(const T& x) {
        auto it = tree_.lower_bound({x, numeric_limits<int>::min()});
        if (it == tree_.end() || it->first != x) return false;
        tree_.erase(it);
        return true;
    }

    int countLess(const T& x) const {
        return static_cast<int>(tree_.order_of_key({x, numeric_limits<int>::min()}));
    }

    int countLessEqual(const T& x) const {
        return static_cast<int>(tree_.order_of_key({x, numeric_limits<int>::max()}));
    }

    T kth(int k) const { return tree_.find_by_order(k)->first; }
    int size() const { return static_cast<int>(tree_.size()); }
#else
    vector<T> data_;

public:
    void insert(const T& x) {
        data_.insert(upper_bound(data_.begin(), data_.end(), x), x);
    }

    bool eraseOne(const T& x) {
        auto it = lower_bound(data_.begin(), data_.end(), x);
        if (it == data_.end() || *it != x) return false;
        data_.erase(it);
        return true;
    }

    int countLess(const T& x) const {
        return static_cast<int>(lower_bound(data_.begin(), data_.end(), x) - data_.begin());
    }

    int countLessEqual(const T& x) const {
        return static_cast<int>(upper_bound(data_.begin(), data_.end(), x) - data_.begin());
    }

    T kth(int k) const { return data_[k]; }
    int size() const { return static_cast<int>(data_.size()); }
#endif
};

int main() {
    OrderedMultiset<int> oms;
    for (int v : {5, 1, 3, 3, 2, 4}) oms.insert(v);
    assert(oms.size() == 6);
    assert(oms.kth(0) == 1 && oms.kth(2) == 3 && oms.kth(5) == 5);
    assert(oms.countLess(3) == 2 && oms.countLessEqual(3) == 4);
    assert(oms.eraseOne(3) && oms.countLessEqual(3) == 3);
    assert(!oms.eraseOne(99));
    cout << "OrderedMultiset C++20 smoke test passed.\n";
    return 0;
}
