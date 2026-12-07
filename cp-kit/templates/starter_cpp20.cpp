#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

#if defined(__GNUC__) && !defined(__clang__)
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
template <typename T>
using ordered_set = __gnu_pbds::tree<
    T,
    __gnu_pbds::null_type,
    std::less<T>,
    __gnu_pbds::rb_tree_tag,
    __gnu_pbds::tree_order_statistics_node_update>;
#endif

using namespace std;

using ll = long long;
using ull = unsigned long long;

[[maybe_unused]] constexpr int MOD = 1'000'000'007;
[[maybe_unused]] constexpr ll INF = numeric_limits<ll>::max() / 4;

// Anti-hack splitmix64 hash for unordered_map / unordered_set on Codeforces
struct CustomHash {
    static uint64_t splitmix64(uint64_t x) {
        x += 0x9e3779b97f4a7c15ULL;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        return x ^ (x >> 31);
    }

    size_t operator()(uint64_t x) const {
        static const uint64_t FIXED_RANDOM =
            chrono::steady_clock::now().time_since_epoch().count();
        return static_cast<size_t>(splitmix64(x + FIXED_RANDOM));
    }
};

template <typename K, typename V>
using safe_map = unordered_map<K, V, CustomHash>;

#ifdef LOCAL
template <typename T>
void dbg_print(const char* name, const T& value) {
    cerr << "[DBG] " << name << " = " << value << '\n';
}
#define DBG(x) dbg_print(#x, (x))
#else
#define DBG(x) ((void)0)
#endif

void solve() {
    int n = 0;
    if (!(cin >> n)) return;
    ll sum = 0;
    for (int i = 0; i < n; ++i) {
        ll x = 0;
        cin >> x;
        sum += x;
    }
    cout << sum << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    if (cin >> t) {
        while (t--) {
            solve();
        }
    }
    return 0;
}
