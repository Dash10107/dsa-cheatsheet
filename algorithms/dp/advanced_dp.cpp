#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

using namespace std;

constexpr long long INF = numeric_limits<long long>::max() / 4;

// O(N log N) Longest Increasing Subsequence with sequence reconstruction.
vector<int> lisReconstruct(const vector<int>& nums) {
    int n = static_cast<int>(nums.size());
    if (n == 0) return {};
    vector<int> tails, tailIdx, parent(n, -1);
    for (int i = 0; i < n; ++i) {
        auto it = lower_bound(tails.begin(), tails.end(), nums[i]);
        int pos = static_cast<int>(it - tails.begin());
        if (it == tails.end()) {
            tails.push_back(nums[i]);
            tailIdx.push_back(i);
        } else {
            *it = nums[i];
            tailIdx[pos] = i;
        }
        if (pos > 0) parent[i] = tailIdx[pos - 1];
    }
    vector<int> seq;
    for (int cur = tailIdx.back(); cur != -1; cur = parent[cur]) {
        seq.push_back(nums[cur]);
    }
    reverse(seq.begin(), seq.end());
    return seq;
}

// 0/1 Knapsack in O(N * W) time, O(W) space.
long long knapsack01(const vector<int>& w, const vector<long long>& v, int cap) {
    vector<long long> dp(cap + 1, 0);
    for (size_t i = 0; i < w.size(); ++i) {
        for (int c = cap; c >= w[i]; --c) {
            dp[c] = max(dp[c], dp[c - w[i]] + v[i]);
        }
    }
    return dp[cap];
}

// CSES Elevator Rides Bitmask DP in O(N * 2^N): min rides with capacity `limit`.
int minRidesBitmask(const vector<long long>& weights, long long limit) {
    int n = static_cast<int>(weights.size());
    if (n == 0) return 0;
    vector<pair<int, long long>> dp(1 << n, {n + 1, 0});
    dp[0] = {1, 0};
    for (int mask = 1; mask < (1 << n); ++mask) {
        pair<int, long long> best = {n + 1, 0};
        for (int rem = mask; rem > 0; rem &= (rem - 1)) {
            int i = static_cast<int>(countr_zero(static_cast<unsigned>(rem)));
            auto [rides, curW] = dp[mask ^ (1 << i)];
            pair<int, long long> cand =
                (curW + weights[i] <= limit) ? make_pair(rides, curW + weights[i])
                                             : make_pair(rides + 1, weights[i]);
            best = min(best, cand);
        }
        dp[mask] = best;
    }
    return dp[(1 << n) - 1].first;
}

// O(M^3) Interval DP: Matrix Chain Multiplication minimum scalar operations.
long long matrixChainMinCost(const vector<long long>& dims) {
    int m = static_cast<int>(dims.size()) - 1;
    if (m <= 1) return 0;
    vector<vector<long long>> dp(m, vector<long long>(m, 0));
    for (int len = 2; len <= m; ++len) {
        for (int l = 0; l + len - 1 < m; ++l) {
            int r = l + len - 1;
            dp[l][r] = INF;
            for (int k = l; k < r; ++k) {
                dp[l][r] = min(dp[l][r], dp[l][k] + dp[k + 1][r] + dims[l] * dims[k + 1] * dims[r + 1]);
            }
        }
    }
    return dp[0][m - 1];
}

int main() {
    auto seq = lisReconstruct({10, 9, 2, 5, 3, 7, 101, 18});
    assert(seq.size() == 4);
    assert(knapsack01({2, 3, 4, 5}, {3, 4, 5, 6}, 5) == 7);
    assert(minRidesBitmask({4, 8, 6, 1}, 10) == 2);
    assert(matrixChainMinCost({10, 30, 5, 60}) == 4500);
    cout << "Advanced DP C++20 smoke test passed.\n";
    return 0;
}
