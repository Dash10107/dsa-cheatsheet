// problem: point_set_range_composite
// template: data-structures/segment-tree/template.cpp
// Composition of linear functions is not commutative, so this checks that the segment tree
// combines left and right parts in the correct order.
#include <cstdio>
#include <utility>

constexpr long long MOD = 998244353;
using Affine = pair<long long, long long>;  // f(x) = first * x + second

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<Affine> fs(n);
    for (auto& [a, b] : fs) scanf("%lld %lld", &a, &b);
    // merge(f, g) = g(f(x)): apply the left function first.
    auto merge = [](const Affine& f, const Affine& g) {
        return Affine{g.first * f.first % MOD, (g.first * f.second + g.second) % MOD};
    };
    IterativeSegmentTree<Affine, decltype(merge)> seg(fs, Affine{1, 0}, merge);
    while (q--) {
        int t;
        scanf("%d", &t);
        if (t == 0) {
            int p;
            long long c, d;
            scanf("%d %lld %lld", &p, &c, &d);
            seg.update(p, Affine{c, d});
        } else {
            int l, r;
            long long x;
            scanf("%d %d %lld", &l, &r, &x);
            Affine f = seg.query(l, r - 1);
            printf("%lld\n", (f.first * x + f.second) % MOD);
        }
    }
}
