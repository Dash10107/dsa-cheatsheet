#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <tuple>
#include <unordered_map>
#include <utility>
#include <vector>

using namespace std;

constexpr long long MOD = 1'000'000'007LL;

long long modPow(long long base, long long exp, long long mod = MOD) {
    long long res = 1;
    base %= mod;
    while (exp > 0) {
        if (exp & 1) res = (res * base) % mod;
        base = (base * base) % mod;
        exp >>= 1;
    }
    return res;
}

// Step-size bucketing: multiply arr[i] by v for i = l, l+k, ..., <= r (prime mod, v % mod != 0).
vector<long long> applyStridedRangeMul(
    vector<long long> arr, const vector<tuple<int, int, int, long long>>& queries) {
    int n = static_cast<int>(arr.size());
    for (auto& x : arr) x %= MOD;
    if (n == 0) return arr;

    int b = max(1, static_cast<int>(sqrt(n)));
    vector<vector<tuple<int, int, long long>>> smallGroups(b);
    for (auto [l, r, k, v] : queries) {
        v %= MOD;
        if (k < b) {
            smallGroups[k].emplace_back(l, r, v);
        } else {
            for (int i = l; i <= r; i += k) arr[i] = (arr[i] * v) % MOD;
        }
    }

    vector<long long> diff(n + b + 1, 1);
    for (int k = 1; k < b; ++k) {
        if (smallGroups[k].empty()) continue;
        fill(diff.begin(), diff.begin() + n + k + 1, 1);
        for (auto [l, r, v] : smallGroups[k]) {
            diff[l] = (diff[l] * v) % MOD;
            int last = l + ((r - l) / k + 1) * k;
            diff[last] = (diff[last] * modPow(v, MOD - 2)) % MOD;
        }
        for (int i = k; i < n; ++i) diff[i] = (diff[i] * diff[i - k]) % MOD;
        for (int i = 0; i < n; ++i) arr[i] = (arr[i] * diff[i]) % MOD;
    }
    return arr;
}

// Mo's Algorithm with serpentine block ordering for offline distinct-value queries [l, r].
vector<int> moDistinctCount(const vector<int>& arr, const vector<pair<int, int>>& queries) {
    int n = static_cast<int>(arr.size());
    int q = static_cast<int>(queries.size());
    if (q == 0) return {};

    vector<int> sortedVals = arr;
    sort(sortedVals.begin(), sortedVals.end());
    sortedVals.erase(unique(sortedVals.begin(), sortedVals.end()), sortedVals.end());
    vector<int> vals(n);
    for (int i = 0; i < n; ++i) {
        vals[i] = static_cast<int>(
            lower_bound(sortedVals.begin(), sortedVals.end(), arr[i]) - sortedVals.begin());
    }

    int b = max(1, static_cast<int>(n / max(1.0, sqrt(q))));
    struct Query {
        int l, r, id, blk;
    };
    vector<Query> qs(q);
    for (int i = 0; i < q; ++i) {
        qs[i] = {queries[i].first, queries[i].second, i, queries[i].first / b};
    }
    sort(qs.begin(), qs.end(), [](const Query& a, const Query& bq) {
        if (a.blk != bq.blk) return a.blk < bq.blk;
        return (a.blk & 1) ? (a.r > bq.r) : (a.r < bq.r);
    });

    vector<int> freq(sortedVals.size(), 0), ans(q, 0);
    int distinct = 0, curL = 0, curR = -1;
    auto add = [&](int idx) {
        if (freq[vals[idx]]++ == 0) ++distinct;
    };
    auto remove = [&](int idx) {
        if (--freq[vals[idx]] == 0) --distinct;
    };

    for (const auto& qr : qs) {
        while (curL > qr.l) add(--curL);
        while (curR < qr.r) add(++curR);
        while (curL < qr.l) remove(curL++);
        while (curR > qr.r) remove(curR--);
        ans[qr.id] = distinct;
    }
    return ans;
}

int main() {
    auto res = applyStridedRangeMul({1, 2, 3, 4, 5}, {{0, 4, 2, 3}, {1, 4, 1, 2}});
    assert(res == (vector<long long>{3, 4, 18, 8, 30}));

    auto mo = moDistinctCount({1, 1, 2, 1, 3}, {{0, 4}, {1, 3}, {2, 4}});
    assert(mo == (vector<int>{3, 2, 3}));

    cout << "Sqrt decomposition & Mo's C++20 smoke test passed.\n";
    return 0;
}
