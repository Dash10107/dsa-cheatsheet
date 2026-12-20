#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <queue>
#include <random>
#include <stdexcept>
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

// Aho-Corasick automaton: O(|T| + sum |P_i|) multi-pattern matching & occurrence counting.
// Propagates visit counts in reverse BFS order along failure links so overlapping patterns stay linear.
template <int ALPHA = 26, char BASE = 'a'>
class AhoCorasick {
    struct Node {
        array<int, ALPHA> next{};
        int fail = 0;
        Node() { next.fill(-1); }
    };

    vector<Node> nodes_;
    vector<int> order_;
    vector<int> patternNode_;
    bool built_ = false;

public:
    AhoCorasick() : nodes_(1) {}

    // Inserts `pattern` before `build()` and returns its 0-based ID (handles duplicates cleanly).
    int addPattern(const string& pattern) {
        assert(!built_);
        for (char ch : pattern) {
            int c = static_cast<unsigned char>(ch) - static_cast<unsigned char>(BASE);
            if (c < 0 || c >= ALPHA) {
                throw std::invalid_argument("character out of configured alphabet range");
            }
        }
        int u = 0;
        for (char ch : pattern) {
            int c = static_cast<unsigned char>(ch) - static_cast<unsigned char>(BASE);
            if (nodes_[u].next[c] == -1) {
                nodes_[u].next[c] = static_cast<int>(nodes_.size());
                nodes_.emplace_back();
            }
            u = nodes_[u].next[c];
        }
        int id = static_cast<int>(patternNode_.size());
        patternNode_.push_back(u);
        return id;
    }

    // Computes failure links and completes automaton transitions via BFS.
    void build() {
        if (built_) return;
        order_.clear();
        order_.reserve(nodes_.size());
        queue<int> q;
        for (int c = 0; c < ALPHA; ++c) {
            int v = nodes_[0].next[c];
            if (v != -1) {
                nodes_[v].fail = 0;
                q.push(v);
                order_.push_back(v);
            } else {
                nodes_[0].next[c] = 0;
            }
        }
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            int failU = nodes_[u].fail;
            for (int c = 0; c < ALPHA; ++c) {
                int v = nodes_[u].next[c];
                if (v != -1) {
                    nodes_[v].fail = nodes_[failU].next[c];
                    q.push(v);
                    order_.push_back(v);
                } else {
                    nodes_[u].next[c] = nodes_[failU].next[c];
                }
            }
        }
        built_ = true;
    }

    // Returns occurrence counts (including overlaps) for every added pattern ID.
    vector<long long> countOccurrences(const string& text) {
        if (!built_) build();
        vector<long long> hits(nodes_.size(), 0);
        hits[0] = 1;
        int u = 0;
        for (char ch : text) {
            int c = static_cast<unsigned char>(ch) - static_cast<unsigned char>(BASE);
            if (c < 0 || c >= ALPHA) {
                u = 0;
                continue;
            }
            u = nodes_[u].next[c];
            ++hits[u];
        }
        for (int i = static_cast<int>(order_.size()) - 1; i >= 0; --i) {
            int v = order_[i];
            hits[nodes_[v].fail] += hits[v];
        }
        vector<long long> counts(patternNode_.size());
        for (size_t i = 0; i < patternNode_.size(); ++i) {
            counts[i] = hits[patternNode_[i]];
        }
        return counts;
    }

    // Returns whether each added pattern occurs at least once in `text`.
    vector<bool> findPresent(const string& text) {
        auto counts = countOccurrences(text);
        vector<bool> present(counts.size());
        for (size_t i = 0; i < counts.size(); ++i) {
            present[i] = counts[i] > 0;
        }
        return present;
    }
};

int main() {
    assert(kmpSearch("ababcababa", "aba") == (vector<int>{0, 5, 7}));
    assert(zFunction("aabxaab") == (vector<int>{7, 1, 0, 0, 3, 1, 0}));

    DoubleRollingHash rh("abacaba");
    assert(rh.equals(0, 3, 4, 7));
    assert(!rh.equals(0, 3, 1, 4));

    assert(longestPalindromicSubstring("cbbd") == "bb");
    assert(longestPalindromicSubstring("racecar") == "racecar");

    AhoCorasick<> ac;
    for (const string& p : {"he", "she", "hers", "his", "he"}) {
        ac.addPattern(p);
    }
    ac.build();
    assert(ac.countOccurrences("ushers") == (vector<long long>{1, 1, 1, 0, 1}));
    assert(ac.findPresent("ushers") == (vector<bool>{true, true, true, false, true}));

    AhoCorasick<256, '\0'> byteAc;
    byteAc.addPattern(string("\x80\xff", 2));
    byteAc.addPattern(string("\xff", 1));
    byteAc.build();
    assert(byteAc.countOccurrences(string("a\x80\xff\xff", 4)) == (vector<long long>{1, 2}));

    AhoCorasick<> rangeAc;
    bool threwOutOfRange = false;
    try {
        rangeAc.addPattern("A");
    } catch (const std::invalid_argument&) {
        threwOutOfRange = true;
    }
    assert(threwOutOfRange);
    (void)threwOutOfRange;
    rangeAc.addPattern("ab");
    rangeAc.build();
    assert(rangeAc.countOccurrences("abAab") == (vector<long long>{2}));

    cout << "String algorithms C++20 smoke test passed.\n";
    return 0;
}
