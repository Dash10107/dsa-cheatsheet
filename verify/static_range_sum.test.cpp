// problem: static_range_sum
// template: algorithms/prefix-sum/template.cpp
#define PROBLEM "https://judge.yosupo.jp/problem/static_range_sum"

#include <cstdio>
#include <vector>
using namespace std;

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;

    PrefixSum ps;
    vector<long long> nums(n);

    for (int i = 0; i < n; i++) {
        scanf("%lld", &nums[i]);
    }

    vector<long long> prefix = ps.buildPrefixSum(nums);

    while (q--) {
        int l, r;
        scanf("%d %d", &l, &r);
        printf("%lld\n", ps.rangeSum(prefix, l, r - 1));
    }

    return 0;
}
