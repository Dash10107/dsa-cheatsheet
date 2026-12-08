// problem: scc
// template: algorithms/graphs/template.cpp
#include <cstdio>

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    vector<vector<int>> adj(n);
    for (int i = 0; i < m; ++i) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a].push_back(b);
    }
    vector<vector<int>> sccs = tarjanScc(n, adj);
    reverse(sccs.begin(), sccs.end());  // template returns reverse topological order
    printf("%d\n", static_cast<int>(sccs.size()));
    for (const auto& comp : sccs) {
        printf("%d", static_cast<int>(comp.size()));
        for (int v : comp) printf(" %d", v);
        printf("\n");
    }
}
