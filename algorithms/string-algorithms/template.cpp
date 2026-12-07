#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <utility>
#include <vector>

using namespace std;

// KMP prefix function: pi[i] = longest proper prefix of s[0..i] that is also a suffix.
vector<int> prefixFunction(const string& s) {
    int n = static_cast<int>(s.size());
    vector<int> pi(n, 0);
    for (int i = 1, j = 0; i < n; ++i) {
        while (j > 0 && s[i] != s[j]) j = pi[j - 1];
        if (s[i] == s[j]) ++j;
        pi[i] = j;
    }
    return pi;
}

// KMP pattern search: all 0-based start indices of `pattern` in `text`.
vector<int> kmpSearch(const string& text, const string& pattern) {
    vector<int> matches;
    int m = static_cast<int>(pattern.size());
    if (m == 0) return matches;
    auto pi = prefixFunction(pattern);
    for (int i = 0, j = 0; i < static_cast<int>(text.size()); ++i) {
        while (j > 0 && text[i] != pattern[j]) j = pi[j - 1];
        if (text[i] == pattern[j]) {
            if (++j == m) {
                matches.push_back(i - m + 1);
                j = pi[j - 1];
            }
        }
    }
    return matches;
}

// Z-function: z[i] = LCP(s, s[i..]) for i > 0, z[0] = n.
vector<int> zFunction(const string& s) {
    int n = static_cast<int>(s.size());
    if (n == 0) return {};
    vector<int> z(n, 0);
    z[0] = n;
    for (int i = 1, l = 0, r = 0; i < n; ++i) {
        if (i <= r) z[i] = min(r - i + 1, z[i - l]);
        while (i + z[i] < n && s[z[i]] == s[i + z[i]]) ++z[i];
        if (i + z[i] - 1 > r) {
            l = i;
            r = i + z[i] - 1;
        }
    }
    return z;
}

// Anti-hack Double Polynomial Rolling Hash (half-open [l, r) slice queries).
class DoubleRollingHash {
    static constexpr long long MOD1 = 1'000'000'007LL;
    static constexpr long long MOD2 = 1'000'000'009LL;

    vector<long long> h1_, h2_, p1_, p2_;

    static long long pickBase() {
        static mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
        return uniform_int_distribution<long long>(257, 1'000'000)(rng);
    }

public:
    explicit DoubleRollingHash(const string& s) {
        long long base = pickBase();
        int n = static_cast<int>(s.size());
        h1_.assign(n + 1, 0);
        h2_.assign(n + 1, 0);
        p1_.assign(n + 1, 1);
        p2_.assign(n + 1, 1);
        for (int i = 0; i < n; ++i) {
            unsigned char c = static_cast<unsigned char>(s[i]);
            h1_[i + 1] = (h1_[i] * base + c) % MOD1;
            h2_[i + 1] = (h2_[i] * base + c) % MOD2;
            p1_[i + 1] = (p1_[i] * base) % MOD1;
            p2_[i + 1] = (p2_[i] * base) % MOD2;
        }
    }

    // Half-open slice s[l..r)
    pair<long long, long long> get(int l, int r) const {
        int len = r - l;
        long long v1 = (h1_[r] - h1_[l] * p1_[len] % MOD1 + MOD1) % MOD1;
        long long v2 = (h2_[r] - h2_[l] * p2_[len] % MOD2 + MOD2) % MOD2;
        return {v1, v2};
    }

    bool equals(int l1, int r1, int l2, int r2) const {
        return (r1 - l1) == (r2 - l2) && get(l1, r1) == get(l2, r2);
    }
};

// Manacher's algorithm: O(N) longest palindromic substring.
string longestPalindromicSubstring(const string& s) {
    if (s.empty()) return "";
    string t = "#";
    t.reserve(2 * s.size() + 1);
    for (char c : s) {
        t.push_back(c);
        t.push_back('#');
    }
    int m = static_cast<int>(t.size());
    vector<int> p(m, 0);
    int center = 0, right = 0, bestLen = 0, bestCenter = 0;
    for (int i = 0; i < m; ++i) {
        if (i < right) p[i] = min(right - i, p[2 * center - i]);
        while (i + p[i] + 1 < m && i - p[i] - 1 >= 0 && t[i + p[i] + 1] == t[i - p[i] - 1]) {
            ++p[i];
        }
        if (i + p[i] > right) {
            center = i;
            right = i + p[i];
        }
        if (p[i] > bestLen) {
            bestLen = p[i];
            bestCenter = i;
        }
    }
    return s.substr((bestCenter - bestLen) / 2, bestLen);
}

int main() {
    assert(kmpSearch("ababcababa", "aba") == (vector<int>{0, 5, 7}));
    assert(zFunction("aabxaab") == (vector<int>{7, 1, 0, 0, 3, 1, 0}));

    DoubleRollingHash rh("abacaba");
    assert(rh.equals(0, 3, 4, 7));
    assert(!rh.equals(0, 3, 1, 4));

    assert(longestPalindromicSubstring("cbbd") == "bb");
    assert(longestPalindromicSubstring("racecar") == "racecar");

    cout << "String algorithms C++20 smoke test passed.\n";
    return 0;
}
