// problem: lca
// template: algorithms/trees/template.cpp
#include <cstdio>

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<vector<int>> adj(n);
    for (int i = 1; i < n; ++i) {
        int p;
        scanf("%d", &p);
        adj[p].push_back(i);
        adj[i].push_back(p);
    }
    BinaryLiftingLCA lca(n, adj, 0);
    while (q--) {
        int u, v;
        scanf("%d %d", &u, &v);
        printf("%d\n", lca.lca(u, v));
    }
}
