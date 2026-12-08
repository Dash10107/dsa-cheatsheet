// problem: staticrmq
// template: data-structures/sparse-table/template.cpp
#include <cstdio>

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<int> a(n);
    for (auto& x : a) scanf("%d", &x);
    SparseTable st(a, [](int x, int y) { return min(x, y); });
    while (q--) {
        int l, r;
        scanf("%d %d", &l, &r);
        printf("%d\n", st.query(l, r - 1));
    }
}
