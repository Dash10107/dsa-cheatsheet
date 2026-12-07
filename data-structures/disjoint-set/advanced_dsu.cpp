#include <cassert>
#include <iostream>
#include <numeric>
#include <optional>
#include <utility>
#include <vector>

using namespace std;

// Weighted (Potential) DSU: asserts val[v] - val[u] == delta and detects contradictions.
class WeightedDSU {
    vector<int> parent_, sz_;
    vector<long long> pot_;

public:
    explicit WeightedDSU(int n) : parent_(n), sz_(n, 1), pot_(n, 0) {
        iota(parent_.begin(), parent_.end(), 0);
    }

    pair<int, long long> find(int x) {
        if (parent_[x] == x) return {x, 0};
        auto [root, pPot] = find(parent_[x]);
        parent_[x] = root;
        pot_[x] += pPot;
        return {root, pot_[x]};
    }

    bool unite(int u, int v, long long delta) {
        auto [ru, pu] = find(u);
        auto [rv, pv] = find(v);
        if (ru == rv) return (pv - pu) == delta;
        if (sz_[ru] < sz_[rv]) {
            parent_[ru] = rv;
            pot_[ru] = pv - pu - delta;
            sz_[rv] += sz_[ru];
        } else {
            parent_[rv] = ru;
            pot_[rv] = pu + delta - pv;
            sz_[ru] += sz_[rv];
        }
        return true;
    }

    optional<long long> diff(int u, int v) {
        auto [ru, pu] = find(u);
        auto [rv, pv] = find(v);
        if (ru != rv) return nullopt;
        return pv - pu;
    }
};

// Rollback DSU: O(log N) union/find without path compression, O(1) per undo step.
class RollbackDSU {
    vector<int> parent_, sz_;
    vector<pair<int, int>> history_;
    int components_;

public:
    explicit RollbackDSU(int n) : parent_(n), sz_(n, 1), components_(n) {
        iota(parent_.begin(), parent_.end(), 0);
    }

    int find(int x) const {
        while (parent_[x] != x) x = parent_[x];
        return x;
    }

    bool unite(int u, int v) {
        int ru = find(u), rv = find(v);
        if (ru == rv) return false;
        if (sz_[ru] < sz_[rv]) swap(ru, rv);
        parent_[rv] = ru;
        sz_[ru] += sz_[rv];
        --components_;
        history_.push_back({rv, ru});
        return true;
    }

    int components() const { return components_; }
    size_t snapshot() const { return history_.size(); }

    void rollback(size_t snap) {
        while (history_.size() > snap) {
            auto [child, par] = history_.back();
            history_.pop_back();
            parent_[child] = child;
            sz_[par] -= sz_[child];
            ++components_;
        }
    }
};

int main() {
    WeightedDSU wd(4);
    assert(wd.unite(0, 1, 5));
    assert(wd.unite(1, 2, 3));
    assert(wd.diff(0, 2) == 8);
    assert(!wd.unite(0, 2, 7));

    RollbackDSU rd(4);
    rd.unite(0, 1);
    auto snap = rd.snapshot();
    rd.unite(1, 2);
    assert(rd.components() == 2);
    rd.rollback(snap);
    assert(rd.components() == 3 && rd.find(0) != rd.find(2));

    cout << "Advanced DSU C++20 smoke test passed.\n";
    return 0;
}
