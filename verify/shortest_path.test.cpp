// problem: shortest_path
// template: algorithms/graphs/template.cpp
#include <cstdio>

int main() {
    int n, m, s, t;
    if (scanf("%d %d %d %d", &n, &m, &s, &t) != 4) return 0;
    vector<vector<pair<int, long long>>> adj(n);
    for (int i = 0; i < m; ++i) {
        int a, b;
        long long c;
        scanf("%d %d %lld", &a, &b, &c);
        adj[a].push_back({b, c});
    }
    auto [dist, parent] = dijkstra(n, adj, s);
    if (dist[t] >= INF) {
        printf("-1\n");
        return 0;
    }
    vector<int> path;
    for (int v = t; v != -1; v = parent[v]) path.push_back(v);
    reverse(path.begin(), path.end());
    printf("%lld %d\n", dist[t], static_cast<int>(path.size()) - 1);
    for (size_t i = 0; i + 1 < path.size(); ++i) printf("%d %d\n", path[i], path[i + 1]);
}
