// problem: point_add_range_sum
// template: data-structures/fenwick-tree/template.cpp
#include <cstdio>

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<long long> a(n);
    for (auto& x : a) scanf("%lld", &x);
    FenwickTree fw(a);
    while (q--) {
        int t;
        scanf("%d", &t);
        if (t == 0) {
            int p;
            long long x;
            scanf("%d %lld", &p, &x);
            fw.add(p, x);
        } else {
            int l, r;
            scanf("%d %d", &l, &r);
            printf("%lld\n", fw.rangeSum(l, r - 1));  // template ranges are inclusive
        }
    }
}
