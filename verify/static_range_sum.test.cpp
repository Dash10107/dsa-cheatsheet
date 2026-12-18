// problem: static_range_sum
// template: algorithms/prefix-sum/template.cpp
#define PROBLEM "https://judge.yosupo.jp/problem/static_range_sum"

#include <cstdio>
#include <vector>
using namespace std;

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;

    vector<long long> prefix(n + 1, 0);

    for (int i = 0; i < n; i++) {
        long long value;
        scanf("%lld", &value);
        prefix[i + 1] = prefix[i] + value;
    }

    while (q--) {
        int l, r;
        scanf("%d %d", &l, &r);
        printf("%lld\n", prefix[r] - prefix[l]);
    }

    return 0;
}
