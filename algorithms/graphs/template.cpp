#include <algorithm>
#include <cassert>
#include <deque>
#include <functional>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <tuple>
#include <utility>
#include <vector>

using namespace std;

constexpr long long INF = numeric_limits<long long>::max() / 4;

// Single-source shortest paths on non-negative weighted graph: O((V + E) log V).
pair<vector<long long>, vector<int>> dijkstra(
    int n, const vector<vector<pair<int, long long>>>& adj, int src) {
    vector<long long> dist(n, INF);
    vector<int> parent(n, -1);
    using State = pair<long long, int>;
    priority_queue<State, vector<State>, greater<State>> pq;

    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d > dist[u]) continue;
        for (auto [v, w] : adj[u]) {
            if (d + w < dist[v]) {
                dist[v] = d + w;
                parent[v] = u;
                pq.push({dist[v], v});
            }
        }
    }
    return {dist, parent};
}

// O(V + E) shortest paths when all edge weights are 0 or 1.
vector<int> zeroOneBfs(int n, const vector<vector<pair<int, int>>>& adj, int src) {
    constexpr int IINF = numeric_limits<int>::max() / 4;
    vector<int> dist(n, IINF);
    deque<int> dq;
    dist[src] = 0;
    dq.push_front(src);
    while (!dq.empty()) {
        int u = dq.front();
        dq.pop_front();
        for (auto [v, w] : adj[u]) {
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                if (w == 0) dq.push_front(v);
                else dq.push_back(v);
            }
        }
    }
    return dist;
}

// Bellman-Ford negative cycle finder & reconstructor (returns empty vector if none).
vector<int> findNegativeCycle(int n, const vector<tuple<int, int, long long>>& edges) {
    vector<long long> dist(n, 0);
    vector<int> parent(n, -1);
    int last = -1;
    for (int i = 0; i < n; ++i) {
        last = -1;
        for (auto [u, v, w] : edges) {
            if (dist[u] + w < dist[v]) {
                dist[v] = dist[u] + w;
                parent[v] = u;
                last = v;
            }
        }
    }
    if (last == -1) return {};
    int x = last;
    for (int i = 0; i < n; ++i) x = parent[x];
    vector<int> cycle;
    for (int cur = x;; cur = parent[cur]) {
        cycle.push_back(cur);
        if (cur == x && cycle.size() > 1) break;
    }
    reverse(cycle.begin(), cycle.end());
    return cycle;
}

// Kahn's Topological Sort (returns empty vector if cycle exists).
vector<int> topologicalSort(int n, const vector<vector<int>>& adj) {
    vector<int> indeg(n, 0);
    for (int u = 0; u < n; ++u) {
        for (int v : adj[u]) indeg[v]++;
    }
    queue<int> q;
    for (int i = 0; i < n; ++i) {
        if (indeg[i] == 0) q.push(i);
    }
    vector<int> order;
    order.reserve(n);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        order.push_back(u);
        for (int v : adj[u]) {
            if (--indeg[v] == 0) q.push(v);
        }
    }
    return static_cast<int>(order.size()) == n ? order : vector<int>{};
}

// Kruskal's MST: returns total weight, or -1 if graph is disconnected.
long long kruskalMstWeight(int n, vector<tuple<long long, int, int>> edges) {
    if (n <= 1) return 0;
    sort(edges.begin(), edges.end());
    vector<int> parent(n), sz(n, 1);
    iota(parent.begin(), parent.end(), 0);
    auto find = [&](auto& self, int x) -> int {
        return parent[x] == x ? x : parent[x] = self(self, parent[x]);
    };
    long long total = 0;
    int taken = 0;
    for (auto [w, u, v] : edges) {
        int ru = find(find, u), rv = find(find, v);
        if (ru == rv) continue;
        if (sz[ru] < sz[rv]) swap(ru, rv);
        parent[rv] = ru;
        sz[ru] += sz[rv];
        total += w;
        if (++taken == n - 1) return total;
    }
    return -1;
}

// Tarjan's Strongly Connected Components (reverse topological order).
// Iterative DFS, so deep graphs (e.g. a path of 10^6 vertices) cannot overflow the call stack.
vector<vector<int>> tarjanScc(int n, const vector<vector<int>>& adj) {
    vector<int> disc(n, -1), low(n, 0), nextEdge(n, 0), st, callStack;
    vector<bool> onStack(n, false);
    vector<vector<int>> sccs;
    int timer = 0;

    auto visit = [&](int u) {
        disc[u] = low[u] = timer++;
        st.push_back(u);
        onStack[u] = true;
        callStack.push_back(u);
    };

    for (int root = 0; root < n; ++root) {
        if (disc[root] != -1) continue;
        visit(root);
        while (!callStack.empty()) {
            int u = callStack.back();
            if (nextEdge[u] < static_cast<int>(adj[u].size())) {
                int v = adj[u][nextEdge[u]++];
                if (disc[v] == -1) {
                    visit(v);
                } else if (onStack[v]) {
                    low[u] = min(low[u], disc[v]);
                }
                continue;
            }
            callStack.pop_back();
            if (!callStack.empty()) {
                int parent = callStack.back();
                low[parent] = min(low[parent], low[u]);
            }
            if (low[u] == disc[u]) {
                vector<int> comp;
                while (true) {
                    int w = st.back();
                    st.pop_back();
                    onStack[w] = false;
                    comp.push_back(w);
                    if (w == u) break;
                }
                sccs.push_back(std::move(comp));
            }
        }
    }
    return sccs;
}

// Tarjan's Bridges on undirected multigraph (safe with parallel edges via edge IDs).
vector<pair<int, int>> findBridges(int n, const vector<pair<int, int>>& edges) {
    vector<vector<pair<int, int>>> adj(n);
    for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
        auto [u, v] = edges[i];
        adj[u].push_back({v, i});
        adj[v].push_back({u, i});
    }
    vector<int> disc(n, -1), low(n, 0);
    vector<pair<int, int>> bridges;
    int timer = 0;

    auto dfs = [&](auto& self, int u, int pe) -> void {
        disc[u] = low[u] = timer++;
        for (auto [v, eid] : adj[u]) {
            if (eid == pe) continue;
            if (disc[v] == -1) {
                self(self, v, eid);
                low[u] = min(low[u], low[v]);
                if (low[v] > disc[u]) bridges.push_back({u, v});
            } else {
                low[u] = min(low[u], disc[v]);
            }
        }
    };

    for (int i = 0; i < n; ++i) {
        if (disc[i] == -1) dfs(dfs, i, -1);
    }
    return bridges;
}

int main() {
    vector<vector<pair<int, long long>>> adj = {
        {{1, 4}, {2, 1}}, {{3, 1}}, {{1, 2}, {3, 5}}, {}
    };
    auto [dist, parent] = dijkstra(4, adj, 0);
    assert(dist == (vector<long long>{0, 3, 1, 4}));

    auto cyc = findNegativeCycle(3, {{0, 1, 1}, {1, 2, -3}, {2, 0, 1}});
    assert(cyc.size() == 4 && cyc.front() == cyc.back());

    assert(kruskalMstWeight(4, {{1, 0, 1}, {2, 1, 2}, {3, 2, 3}, {10, 0, 3}}) == 6);

    auto sccs = tarjanScc(4, {{1}, {2}, {0, 3}, {}});
    assert(sccs.size() == 2);

    auto bridges = findBridges(4, {{0, 1}, {1, 2}, {2, 0}, {1, 3}});
    assert(bridges.size() == 1);

    cout << "Graph algorithms C++20 smoke test passed.\n";
    return 0;
}
