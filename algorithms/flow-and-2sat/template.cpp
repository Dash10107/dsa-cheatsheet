#include <algorithm>
#include <cassert>
#include <iostream>
#include <limits>
#include <optional>
#include <queue>
#include <vector>

using namespace std;

// Dinic's Maximum Flow & Min-Cut (0-indexed vertices 0..n-1).
class Dinic {
    struct Edge {
        int to, rev;
        long long cap;
    };

    static constexpr long long INF = numeric_limits<long long>::max() / 4;
    int n_;
    vector<vector<Edge>> adj_;
    vector<int> level_, ptr_;

    bool bfs(int s, int t) {
        fill(level_.begin(), level_.end(), -1);
        queue<int> q;
        level_[s] = 0;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (const auto& e : adj_[u]) {
                if (e.cap > 0 && level_[e.to] == -1) {
                    level_[e.to] = level_[u] + 1;
                    q.push(e.to);
                }
            }
        }
        return level_[t] != -1;
    }

    long long dfs(int u, int t, long long pushed) {
        if (u == t || pushed == 0) return pushed;
        for (int& cid = ptr_[u]; cid < static_cast<int>(adj_[u].size()); ++cid) {
            auto& e = adj_[u][cid];
            if (e.cap > 0 && level_[e.to] == level_[u] + 1) {
                long long tr = dfs(e.to, t, min(pushed, e.cap));
                if (tr > 0) {
                    e.cap -= tr;
                    adj_[e.to][e.rev].cap += tr;
                    return tr;
                }
            }
        }
        return 0;
    }

public:
    explicit Dinic(int n) : n_(n), adj_(n), level_(n), ptr_(n) {}

    void addEdge(int u, int v, long long cap) {
        Edge fwd{v, static_cast<int>(adj_[v].size()), cap};
        Edge rev{u, static_cast<int>(adj_[u].size()), 0};
        adj_[u].push_back(fwd);
        adj_[v].push_back(rev);
    }

    long long maxFlow(int s, int t) {
        long long total = 0;
        while (bfs(s, t)) {
            fill(ptr_.begin(), ptr_.end(), 0);
            while (long long pushed = dfs(s, t, INF)) {
                total += pushed;
            }
        }
        return total;
    }

    vector<bool> minCutReachable(int s) const {
        vector<bool> vis(n_, false);
        vector<int> st = {s};
        vis[s] = true;
        while (!st.empty()) {
            int u = st.back();
            st.pop_back();
            for (const auto& e : adj_[u]) {
                if (e.cap > 0 && !vis[e.to]) {
                    vis[e.to] = true;
                    st.push_back(e.to);
                }
            }
        }
        return vis;
    }
};

// O(N + M) 2-SAT solver via Tarjan's SCC.
class TwoSAT {
    int n_;
    vector<vector<int>> adj_;

    static int lit(int x, bool val) { return (x << 1) | (val ? 1 : 0); }

public:
    explicit TwoSAT(int n) : n_(n), adj_(2 * n) {}

    void addClause(int x, bool vx, int y, bool vy) {
        int lx = lit(x, vx), ly = lit(y, vy);
        adj_[lx ^ 1].push_back(ly);
        adj_[ly ^ 1].push_back(lx);
    }

    void setValue(int x, bool val) { addClause(x, val, x, val); }

    // Tarjan SCC on the implication graph, using an iterative DFS so that long implication
    // chains (up to 2 * 10^6 literals) cannot overflow the call stack.
    optional<vector<bool>> solve() const {
        int m = 2 * n_;
        vector<int> disc(m, -1), low(m, 0), comp(m, -1), nextEdge(m, 0), st, callStack;
        vector<bool> onStack(m, false);
        int timer = 0, compCnt = 0;

        auto visit = [&](int u) {
            disc[u] = low[u] = timer++;
            st.push_back(u);
            onStack[u] = true;
            callStack.push_back(u);
        };

        for (int root = 0; root < m; ++root) {
            if (disc[root] != -1) continue;
            visit(root);
            while (!callStack.empty()) {
                int u = callStack.back();
                if (nextEdge[u] < static_cast<int>(adj_[u].size())) {
                    int v = adj_[u][nextEdge[u]++];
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
                    while (true) {
                        int w = st.back();
                        st.pop_back();
                        onStack[w] = false;
                        comp[w] = compCnt;
                        if (w == u) break;
                    }
                    ++compCnt;
                }
            }
        }

        vector<bool> ans(n_, false);
        for (int x = 0; x < n_; ++x) {
            if (comp[2 * x] == comp[2 * x + 1]) return nullopt;
            ans[x] = comp[2 * x + 1] < comp[2 * x];
        }
        return ans;
    }
};

int main() {
    Dinic mf(4);
    mf.addEdge(0, 1, 3);
    mf.addEdge(0, 2, 2);
    mf.addEdge(1, 2, 1);
    mf.addEdge(1, 3, 2);
    mf.addEdge(2, 3, 3);
    assert(mf.maxFlow(0, 3) == 5);
    auto inS = mf.minCutReachable(0);
    assert(inS[0] && !inS[3]);

    TwoSAT sat(3);
    sat.addClause(0, true, 1, true);
    sat.addClause(1, false, 2, true);
    sat.setValue(0, false);
    auto ans = sat.solve();
    assert(ans.has_value() && (*ans == vector<bool>{false, true, true}));

    cout << "Dinic & TwoSAT C++20 smoke test passed.\n";
    return 0;
}
