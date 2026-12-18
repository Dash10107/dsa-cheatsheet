#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

// 100% Iterative Heavy-Light Decomposition (HLD) for 0-indexed trees (0..n-1).
//
// - Build: O(N) time, O(N) space, zero recursion (safe for N = 2e5 path trees).
// - lca(u, v): O(log N)
// - path_ranges(u, v, is_edge): O(log N) 0-indexed inclusive [l, r] intervals.
//   When is_edge=true, edge (parent[x], x) is stored at base index pos[x].
// - subtree_range(u): O(1) 0-indexed inclusive [l, r] = [pos[u], pos[u] + size[u] - 1].
struct HLD {
    int n = 0;
    int root = 0;
    vector<int> parent;
    vector<int> depth;
    vector<int> size;
    vector<int> heavy;
    vector<int> head;
    vector<int> pos;

    HLD() = default;

    HLD(int n_, const vector<vector<int>>& adj, int root_ = 0)
        : n(n_),
          root(root_),
          parent(max(0, n_), -1),
          depth(max(0, n_), 0),
          size(max(0, n_), 1),
          heavy(max(0, n_), -1),
          head(max(0, n_), 0),
          pos(max(0, n_), 0) {
        if (n <= 0) {
            throw invalid_argument("n must be positive");
        }
        if (root < 0 || root >= n) {
            throw out_of_range("root out of range");
        }
        if (static_cast<int>(adj.size()) != n) {
            throw invalid_argument("adj.size() must equal n");
        }

        // Pass 1a: Flat-list BFS to establish parent, depth, and topological order.
        vector<bool> visited(n, false);
        vector<int> order;
        order.reserve(n);
        visited[root] = true;
        order.push_back(root);

        for (size_t i = 0; i < order.size(); ++i) {
            int u = order[i];
            int du = depth[u] + 1;
            for (int v : adj[u]) {
                if (v < 0 || v >= n) {
                    throw out_of_range("edge endpoint out of range");
                }
                if (!visited[v]) {
                    visited[v] = true;
                    parent[v] = u;
                    depth[v] = du;
                    order.push_back(v);
                }
            }
        }

        if (static_cast<int>(order.size()) != n) {
            throw invalid_argument("graph is disconnected");
        }

        // Pass 1b: Reverse topological order for subtree sizes and heavy children.
        for (int i = n - 1; i >= 0; --i) {
            int u = order[i];
            int p = parent[u];
            if (p != -1) {
                size[p] += size[u];
                if (heavy[p] == -1 || size[u] > size[heavy[p]]) {
                    heavy[p] = u;
                }
            }
        }

        // Pass 2: Iterative DFS visiting heavy child first so chains and subtrees are contiguous.
        int timer = 0;
        vector<pair<int, int>> st;
        st.reserve(n);
        st.emplace_back(root, root);
        while (!st.empty()) {
            auto [u, h] = st.back();
            st.pop_back();
            head[u] = h;
            pos[u] = timer++;

            int hu = heavy[u];
            for (int v : adj[u]) {
                if (parent[v] == u && v != hu) {
                    st.emplace_back(v, v);
                }
            }
            if (hu != -1) {
                st.emplace_back(hu, h);
            }
        }
    }

    int lca(int u, int v) const {
        validate_node(u);
        validate_node(v);
        while (head[u] != head[v]) {
            if (depth[head[u]] < depth[head[v]]) swap(u, v);
            u = parent[head[u]];
        }
        return depth[u] < depth[v] ? u : v;
    }

    vector<pair<int, int>> path_ranges(int u, int v, bool is_edge = false) const {
        validate_node(u);
        validate_node(v);
        vector<pair<int, int>> ranges;
        while (head[u] != head[v]) {
            if (depth[head[u]] < depth[head[v]]) swap(u, v);
            ranges.emplace_back(pos[head[u]], pos[u]);
            u = parent[head[u]];
        }
        if (depth[u] > depth[v]) swap(u, v);
        if (!is_edge) {
            ranges.emplace_back(pos[u], pos[v]);
        } else if (u != v) {
            ranges.emplace_back(pos[u] + 1, pos[v]);
        }
        return ranges;
    }

    pair<int, int> subtree_range(int u) const {
        validate_node(u);
        return {pos[u], pos[u] + size[u] - 1};
    }

private:
    void validate_node(int u) const {
        if (u < 0 || u >= n) {
            throw out_of_range("vertex out of range");
        }
    }
};

int main() {
    // Smoke test on a small tree
    {
        vector<vector<int>> adj = {
            {1, 2},
            {0, 3, 4},
            {0, 5},
            {1},
            {1},
            {2},
        };
        HLD hld(6, adj, 0);
        assert(hld.lca(3, 4) == 1);
        assert(hld.lca(3, 5) == 0);
        assert(hld.lca(4, 1) == 1);

        auto [sl, sr] = hld.subtree_range(1);
        assert(sr - sl + 1 == 3);
        assert(hld.path_ranges(4, 4, true).empty());
    }

    // Randomized brute-force differential test (path sum, path max, subtree sum)
    mt19937_64 rng(42);
    for (int trial = 0; trial < 40; ++trial) {
        int n = static_cast<int>(rng() % 60) + 1;
        vector<vector<int>> adj(n);
        for (int v = 1; v < n; ++v) {
            int p = static_cast<int>(rng() % static_cast<uint64_t>(v));
            adj[p].push_back(v);
            adj[v].push_back(p);
        }
        int root = static_cast<int>(rng() % static_cast<uint64_t>(n));
        HLD hld(n, adj, root);

        vector<long long> vals(n);
        vector<long long> base(n);
        for (int i = 0; i < n; ++i) {
            vals[i] = static_cast<long long>(rng() % 2001) - 1000;
            base[hld.pos[i]] = vals[i];
        }

        // Brute-force parent & depth from root for verification
        vector<int> bf_parent(n, -1), bf_depth(n, 0);
        vector<int> q = {root};
        for (size_t i = 0; i < q.size(); ++i) {
            int u = q[i];
            for (int v : adj[u]) {
                if (v != bf_parent[u]) {
                    bf_parent[v] = u;
                    bf_depth[v] = bf_depth[u] + 1;
                    q.push_back(v);
                }
            }
        }

        for (int step = 0; step < 50; ++step) {
            if (rng() % 4 == 0) {
                int u = static_cast<int>(rng() % static_cast<uint64_t>(n));
                long long nv = static_cast<long long>(rng() % 2001) - 1000;
                vals[u] = nv;
                base[hld.pos[u]] = nv;
            } else {
                int u = static_cast<int>(rng() % static_cast<uint64_t>(n));
                int v = static_cast<int>(rng() % static_cast<uint64_t>(n));

                // Brute-force path nodes
                int a = u, b = v;
                long long bf_sum = 0;
                long long bf_max = numeric_limits<long long>::min();
                while (a != b) {
                    if (bf_depth[a] < bf_depth[b]) swap(a, b);
                    bf_sum += vals[a];
                    bf_max = max(bf_max, vals[a]);
                    a = bf_parent[a];
                }
                bf_sum += vals[a];
                bf_max = max(bf_max, vals[a]);
                assert(hld.lca(u, v) == a);

                long long hld_sum = 0;
                long long hld_max = numeric_limits<long long>::min();
                for (auto [l, r] : hld.path_ranges(u, v)) {
                    for (int idx = l; idx <= r; ++idx) {
                        hld_sum += base[idx];
                        hld_max = max(hld_max, base[idx]);
                    }
                }
                assert(hld_sum == bf_sum);
                assert(hld_max == bf_max);

                auto [sl, sr] = hld.subtree_range(u);
                long long hld_sub = 0;
                for (int idx = sl; idx <= sr; ++idx) {
                    hld_sub += base[idx];
                }
                long long bf_sub = 0;
                for (int x = 0; x < n; ++x) {
                    int cur = x;
                    while (cur != -1 && cur != u) cur = bf_parent[cur];
                    if (cur == u) bf_sub += vals[x];
                }
                assert(hld_sub == bf_sub);
            }
        }
    }

    cout << "HLD smoke and differential tests passed." << endl;
    return 0;
}
