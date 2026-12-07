#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;

// Bottom-up Generic Monoid Segment Tree (0-indexed inclusive [l, r]).
// Safe for non-commutative monoids (keeps left/right accumulators separate).
template <typename T, typename Merge>
class IterativeSegmentTree {
    int n_ = 0;
    int size_ = 1;
    T identity_;
    Merge merge_;
    vector<T> tree_;

public:
    IterativeSegmentTree(const vector<T>& arr, T identity, Merge merge)
        : n_(static_cast<int>(arr.size())), identity_(identity), merge_(merge) {
        while (size_ < n_) size_ <<= 1;
        tree_.assign(2 * size_, identity_);
        for (int i = 0; i < n_; ++i) tree_[size_ + i] = arr[i];
        for (int i = size_ - 1; i >= 1; --i) {
            tree_[i] = merge_(tree_[i << 1], tree_[(i << 1) | 1]);
        }
    }

    void update(int idx, const T& val) {
        int pos = idx + size_;
        tree_[pos] = val;
        for (pos >>= 1; pos >= 1; pos >>= 1) {
            tree_[pos] = merge_(tree_[pos << 1], tree_[(pos << 1) | 1]);
        }
    }

    T query(int l, int r) const {
        if (l > r) return identity_;
        T resL = identity_;
        T resR = identity_;
        for (l += size_, r += size_; l <= r; l >>= 1, r >>= 1) {
            if (l & 1) resL = merge_(resL, tree_[l++]);
            if (!(r & 1)) resR = merge_(tree_[r--], resR);
        }
        return merge_(resL, resR);
    }
};

// Lazy Segment Tree supporting simultaneous rangeAdd + rangeAssign + rangeSum/Min/Max.
// All ranges are 0-indexed inclusive [l, r].
class LazySegmentTree {
    static constexpr long long INF = numeric_limits<long long>::max() / 4;

    int n_ = 0;
    vector<long long> sumT_, minT_, maxT_, lazyAdd_, lazySet_;
    vector<bool> hasSet_;

    void pull(int node) {
        int lc = node << 1, rc = lc | 1;
        sumT_[node] = sumT_[lc] + sumT_[rc];
        minT_[node] = min(minT_[lc], minT_[rc]);
        maxT_[node] = max(maxT_[lc], maxT_[rc]);
    }

    void build(int node, int l, int r, const vector<long long>& arr) {
        if (l == r) {
            sumT_[node] = minT_[node] = maxT_[node] = arr[l];
            return;
        }
        int mid = (l + r) >> 1;
        build(node << 1, l, mid, arr);
        build((node << 1) | 1, mid + 1, r, arr);
        pull(node);
    }

    void applySet(int node, int l, int r, long long val) {
        sumT_[node] = val * (r - l + 1);
        minT_[node] = val;
        maxT_[node] = val;
        hasSet_[node] = true;
        lazySet_[node] = val;
        lazyAdd_[node] = 0;
    }

    void applyAdd(int node, int l, int r, long long delta) {
        sumT_[node] += delta * (r - l + 1);
        minT_[node] += delta;
        maxT_[node] += delta;
        if (hasSet_[node]) {
            lazySet_[node] += delta;
        } else {
            lazyAdd_[node] += delta;
        }
    }

    void push(int node, int l, int r) {
        int mid = (l + r) >> 1;
        int lc = node << 1, rc = lc | 1;
        if (hasSet_[node]) {
            applySet(lc, l, mid, lazySet_[node]);
            applySet(rc, mid + 1, r, lazySet_[node]);
            hasSet_[node] = false;
        }
        if (lazyAdd_[node] != 0) {
            applyAdd(lc, l, mid, lazyAdd_[node]);
            applyAdd(rc, mid + 1, r, lazyAdd_[node]);
            lazyAdd_[node] = 0;
        }
    }

    void updateAdd(int node, int l, int r, int ql, int qr, long long delta) {
        if (ql <= l && r <= qr) {
            applyAdd(node, l, r, delta);
            return;
        }
        push(node, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) updateAdd(node << 1, l, mid, ql, qr, delta);
        if (qr > mid) updateAdd((node << 1) | 1, mid + 1, r, ql, qr, delta);
        pull(node);
    }

    void updateSet(int node, int l, int r, int ql, int qr, long long val) {
        if (ql <= l && r <= qr) {
            applySet(node, l, r, val);
            return;
        }
        push(node, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) updateSet(node << 1, l, mid, ql, qr, val);
        if (qr > mid) updateSet((node << 1) | 1, mid + 1, r, ql, qr, val);
        pull(node);
    }

    long long querySum(int node, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return sumT_[node];
        push(node, l, r);
        int mid = (l + r) >> 1;
        long long res = 0;
        if (ql <= mid) res += querySum(node << 1, l, mid, ql, qr);
        if (qr > mid) res += querySum((node << 1) | 1, mid + 1, r, ql, qr);
        return res;
    }

    long long queryMin(int node, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return minT_[node];
        push(node, l, r);
        int mid = (l + r) >> 1;
        long long res = INF;
        if (ql <= mid) res = min(res, queryMin(node << 1, l, mid, ql, qr));
        if (qr > mid) res = min(res, queryMin((node << 1) | 1, mid + 1, r, ql, qr));
        return res;
    }

    long long queryMax(int node, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return maxT_[node];
        push(node, l, r);
        int mid = (l + r) >> 1;
        long long res = -INF;
        if (ql <= mid) res = max(res, queryMax(node << 1, l, mid, ql, qr));
        if (qr > mid) res = max(res, queryMax((node << 1) | 1, mid + 1, r, ql, qr));
        return res;
    }

public:
    explicit LazySegmentTree(const vector<long long>& arr) : n_(static_cast<int>(arr.size())) {
        int cap = max(1, 4 * n_);
        sumT_.assign(cap, 0);
        minT_.assign(cap, INF);
        maxT_.assign(cap, -INF);
        lazyAdd_.assign(cap, 0);
        lazySet_.assign(cap, 0);
        hasSet_.assign(cap, false);
        if (n_ > 0) build(1, 0, n_ - 1, arr);
    }

    void rangeAdd(int l, int r, long long delta) {
        if (n_ > 0 && l <= r) updateAdd(1, 0, n_ - 1, l, r, delta);
    }

    void rangeAssign(int l, int r, long long val) {
        if (n_ > 0 && l <= r) updateSet(1, 0, n_ - 1, l, r, val);
    }

    long long rangeSum(int l, int r) {
        return (n_ > 0 && l <= r) ? querySum(1, 0, n_ - 1, l, r) : 0;
    }

    long long rangeMin(int l, int r) {
        return (n_ > 0 && l <= r) ? queryMin(1, 0, n_ - 1, l, r) : INF;
    }

    long long rangeMax(int l, int r) {
        return (n_ > 0 && l <= r) ? queryMax(1, 0, n_ - 1, l, r) : -INF;
    }
};

int main() {
    // Test IterativeSegmentTree with a non-commutative Max-Subarray-Sum monoid
    struct Node {
        long long total, pref, suff, best;
    };
    constexpr long long NEG = numeric_limits<long long>::min() / 4;
    auto makeNode = [](long long x) { return Node{x, x, x, x}; };
    auto mergeNode = [](const Node& a, const Node& b) {
        if (a.best == NEG) return b;
        if (b.best == NEG) return a;
        return Node{
            a.total + b.total,
            max(a.pref, a.total + b.pref),
            max(b.suff, b.total + a.suff),
            max({a.best, b.best, a.suff + b.pref}),
        };
    };

    vector<Node> leaves;
    for (long long x : {-2LL, 1LL, -3LL, 4LL, -1LL, 2LL, 1LL, -5LL, 4LL}) {
        leaves.push_back(makeNode(x));
    }
    IterativeSegmentTree seg(leaves, Node{0, NEG, NEG, NEG}, mergeNode);
    assert(seg.query(0, 8).best == 6); // [4, -1, 2, 1]
    seg.update(4, makeNode(10));
    assert(seg.query(3, 6).best == 17); // [4, 10, 2, 1]

    // Test LazySegmentTree with interleaved add & assign
    LazySegmentTree lazy({1, 2, 3, 4, 5});
    lazy.rangeAdd(1, 3, 10);
    assert(lazy.rangeSum(0, 4) == 45);
    assert(lazy.rangeMin(0, 4) == 1);
    assert(lazy.rangeMax(0, 4) == 14);
    lazy.rangeAssign(2, 4, 7);
    assert(lazy.rangeSum(0, 4) == 34);
    lazy.rangeAdd(0, 4, -2);
    assert(lazy.rangeMin(0, 4) == -1);

    cout << "SegmentTree suite C++20 smoke test passed.\n";
    return 0;
}
