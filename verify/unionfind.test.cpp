// problem: unionfind
// template: data-structures/disjoint-set/template.cpp
#include <cstdio>

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    DisjointSet ds(n);
    while (q--) {
        int t, u, v;
        scanf("%d %d %d", &t, &u, &v);
        if (t == 0) {
            ds.unionSets(u, v);
        } else {
            printf("%d\n", ds.connected(u, v) ? 1 : 0);
        }
    }
}
