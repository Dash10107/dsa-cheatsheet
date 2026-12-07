#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;

// Transposed Binary Lifting LCA: up[j][node] layout with bit_width instant jumps.
class BinaryLiftingLCA {
    int n_ = 0;
    int log_ = 1;
    vector<vector<int>> up_;
    vector<int> depth_;

public:
    BinaryLiftingLCA(int n, const vector<vector<int>>& adj, int root = 0)
        : n_(n),
          log_(max(1, static_cast<int>(bit_width(static_cast<unsigned>(max(1, n)))))),
          up_(log_, vector<int>(n, root)),
          depth_(n, 0) {
        vector<bool> vis(n, false);
        vector<int> order;
        order.reserve(n);
        vis[root] = true;
        order.push_back(root);

        for (size_t i = 0; i < order.size(); ++i) {
            int u = order[i];
            for (int v : adj[u]) {
                if (!vis[v]) {
                    vis[v] = true;
                    up_[0][v] = u;
                    depth_[v] = depth_[u] + 1;
                    order.push_back(v);
                }
            }
        }
        for (int j = 1; j < log_; ++j) {
            for (int i = 0; i < n_; ++i) {
                up_[j][i] = up_[j - 1][up_[j - 1][i]];
            }
        }
    }

    int kthAncestor(int u, int k) const {
        if (k > depth_[u]) return -1;
        while (k > 0) {
            int j = static_cast<int>(bit_width(static_cast<unsigned>(k))) - 1;
            u = up_[j][u];
            k ^= (1 << j);
        }
        return u;
    }

    int lca(int u, int v) const {
        if (depth_[u] < depth_[v]) swap(u, v);
        int diff = depth_[u] - depth_[v];
        while (diff > 0) {
            int j = static_cast<int>(bit_width(static_cast<unsigned>(diff))) - 1;
            u = up_[j][u];
            diff ^= (1 << j);
        }
        if (u == v) return u;
        for (int j = log_ - 1; j >= 0; --j) {
            if (up_[j][u] != up_[j][v]) {
                u = up_[j][u];
                v = up_[j][v];
            }
        }
        return up_[0][u];
    }

    int distance(int u, int v) const {
        int w = lca(u, v);
        return depth_[u] + depth_[v] - 2 * depth_[w];
    }
};

// Iterative Euler Tour: subtree of u corresponds to inclusive [tin[u], tout[u]].
struct EulerTour {
    vector<int> tin, tout, order;

    EulerTour(int n, const vector<vector<int>>& adj, int root = 0)
        : tin(n, 0), tout(n, 0) {
        order.reserve(n);
        vector<int> parent(n, -1);
        vector<int> st = {root};
        while (!st.empty()) {
            int u = st.back();
            st.pop_back();
            if (u >= 0) {
                tin[u] = static_cast<int>(order.size());
                order.push_back(u);
                st.push_back(~u);
                for (int v : adj[u]) {
                    if (v != parent[u]) {
                        parent[v] = u;
                        st.push_back(v);
                    }
                }
            } else {
                tout[~u] = static_cast<int>(order.size()) - 1;
            }
        }
    }
};

// Two-pass iterative Rerooting DP: sum of distances from every node to all others.
vector<long long> sumOfDistancesRerooting(int n, const vector<vector<int>>& adj, int root = 0) {
    if (n <= 1) return vector<long long>(n, 0);
    vector<int> parent(n, -1), order;
    order.reserve(n);
    order.push_back(root);
    for (size_t i = 0; i < order.size(); ++i) {
        int u = order[i];
        for (int v : adj[u]) {
            if (v != parent[u]) {
                parent[v] = u;
                order.push_back(v);
            }
        }
    }
    vector<long long> subSize(n, 1), ans(n, 0);
    for (int i = n - 1; i >= 1; --i) {
        int u = order[i], p = parent[u];
        subSize[p] += subSize[u];
        ans[p] += ans[u] + subSize[u];
    }
    for (int i = 1; i < n; ++i) {
        int u = order[i], p = parent[u];
        ans[u] = ans[p] + (n - 2 * subSize[u]);
    }
    return ans;
}

// Iterative Small-to-Large Merging (DSU on Tree): distinct colors in each subtree.
vector<int> distinctColorsSmallToLarge(
    int n, const vector<vector<int>>& adj, const vector<int>& colors, int root = 0) {
    vector<int> parent(n, -1), order;
    order.reserve(n);
    order.push_back(root);
    for (size_t i = 0; i < order.size(); ++i) {
        int u = order[i];
        for (int v : adj[u]) {
            if (v != parent[u]) {
                parent[v] = u;
                order.push_back(v);
            }
        }
    }
    vector<unordered_set<int>> sets(n);
    for (int i = 0; i < n; ++i) sets[i].insert(colors[i]);
    vector<int> ans(n, 0);
    for (int i = n - 1; i >= 0; --i) {
        int u = order[i], p = parent[u];
        ans[u] = static_cast<int>(sets[u].size());
        if (p != -1) {
            if (sets[u].size() > sets[p].size()) swap(sets[p], sets[u]);
            for (int c : sets[u]) sets[p].insert(c);
            sets[u].clear();
        }
    }
    return ans;
}

int main() {
    vector<vector<int>> adj = {{1, 2}, {0, 3, 4}, {0}, {1}, {1}};
    BinaryLiftingLCA lca(5, adj, 0);
    assert(lca.lca(3, 4) == 1);
    assert(lca.distance(3, 2) == 3);
    assert(lca.kthAncestor(4, 2) == 0);
    assert(lca.kthAncestor(4, 3) == -1);

    EulerTour et(5, adj, 0);
    assert(et.tout[1] - et.tin[1] + 1 == 3);

    auto reroot = sumOfDistancesRerooting(5, adj, 0);
    assert(reroot == (vector<long long>{6, 5, 9, 8, 8}));

    auto distinct = distinctColorsSmallToLarge(5, adj, {1, 2, 1, 2, 3}, 0);
    assert(distinct == (vector<int>{3, 2, 1, 1, 1}));

    cout << "Tree algorithms C++20 smoke test passed.\n";
    return 0;
}
