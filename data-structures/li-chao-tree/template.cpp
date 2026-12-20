#include <algorithm>
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

// Dynamic (Sparse) Li Chao Segment Tree over integer coordinates [lo, hi].
// Supports online add_line(m, b) in O(log(hi - lo)) amortized time
// (O(N + log(hi - lo)) worst-case on vector reallocation; call reserve() to avoid)
// and query(x) in O(log(hi - lo)) worst-case time, using O(N) space for N lines.
// Uses __int128 internally so m * x + b comparisons never overflow 64-bit integers.
// query(x) returns long long and throws std::overflow_error if the optimum
// falls outside [LLONG_MIN, LLONG_MAX].
class LiChaoTree {
public:
    static constexpr long long INF = numeric_limits<long long>::max() / 2;

    explicit LiChaoTree(
        long long lo = -1'000'000'000LL,
        long long hi = 1'000'000'000LL,
        bool minimize = true
    )
        : lo_(lo), hi_(hi), minimize_(minimize) {
        assert(lo <= hi);
    }

    void reserve(size_t max_lines) {
        nodes_.reserve(max_lines);
    }

    void add_line(long long m, long long b) {
        Line nw{m, b};
        if (nodes_.empty()) {
            nodes_.push_back(Node{nw, -1, -1});
            return;
        }

        // Stack-allocated rollback log keeps add_line strong-exception-safe if push_back throws.
        pair<int, Line> trail[66];
        int trail_len = 0;

        int u = 0;
        long long l = lo_, r = hi_;
        try {
            while (true) {
                long long mid = std::midpoint(l, r);
                if (better(eval(nw, mid), eval(nodes_[u].line, mid))) {
                    trail[trail_len++] = {u, nodes_[u].line};
                    swap(nw, nodes_[u].line);
                }
                if (l == r) return;

                if (better(eval(nw, l), eval(nodes_[u].line, l))) {
                    if (nodes_[u].left == -1) {
                        int idx = static_cast<int>(nodes_.size());
                        nodes_.push_back(Node{nw, -1, -1});
                        nodes_[u].left = idx;
                        return;
                    }
                    u = nodes_[u].left;
                    r = mid;
                } else if (better(eval(nw, r), eval(nodes_[u].line, r))) {
                    if (nodes_[u].right == -1) {
                        int idx = static_cast<int>(nodes_.size());
                        nodes_.push_back(Node{nw, -1, -1});
                        nodes_[u].right = idx;
                        return;
                    }
                    u = nodes_[u].right;
                    l = mid + 1;
                } else {
                    return;
                }
            }
        } catch (...) {
            while (trail_len > 0) {
                const auto& [idx, old_line] = trail[--trail_len];
                nodes_[idx].line = old_line;
            }
            throw;
        }
    }

    long long query(long long x) const {
        assert(lo_ <= x && x <= hi_);
        if (nodes_.empty()) return minimize_ ? INF : -INF;

        int u = 0;
        long long l = lo_, r = hi_;
        __int128 res = eval(nodes_[0].line, x);
        while (u != -1) {
            __int128 val = eval(nodes_[u].line, x);
            if (better(val, res)) res = val;
            if (l == r) break;
            long long mid = std::midpoint(l, r);
            if (x <= mid) {
                u = nodes_[u].left;
                r = mid;
            } else {
                u = nodes_[u].right;
                l = mid + 1;
            }
        }

        constexpr __int128 kMinLL = static_cast<__int128>(numeric_limits<long long>::min());
        constexpr __int128 kMaxLL = static_cast<__int128>(numeric_limits<long long>::max());
        if (res < kMinLL || res > kMaxLL) {
            throw overflow_error("LiChaoTree::query result overflows long long");
        }
        return static_cast<long long>(res);
    }

private:
    struct Line {
        long long m;
        long long b;
    };

    struct Node {
        Line line;
        int left = -1;
        int right = -1;
    };

    long long lo_;
    long long hi_;
    bool minimize_;
    vector<Node> nodes_;

    static __int128 eval(const Line& ln, long long x) {
        return static_cast<__int128>(ln.m) * x + ln.b;
    }

    bool better(__int128 a, __int128 b) const {
        return minimize_ ? (a < b) : (a > b);
    }
};

int main() {
    LiChaoTree lctMin(-100, 100, true);
    assert(lctMin.query(0) == LiChaoTree::INF);
    lctMin.add_line(2, 3);
    lctMin.add_line(-1, 5);
    lctMin.add_line(0, 4);
    assert(lctMin.query(-10) == -17);
    assert(lctMin.query(0) == 3);
    assert(lctMin.query(2) == 3);
    assert(lctMin.query(10) == -5);

    LiChaoTree lctMax(-100, 100, false);
    assert(lctMax.query(0) == -LiChaoTree::INF);
    lctMax.add_line(2, 3);
    lctMax.add_line(-1, 5);
    assert(lctMax.query(-10) == 15);
    assert(lctMax.query(10) == 23);

    // Wide-domain midpoint check ([-1, LLONG_MAX] and [-3, -2]) without signed overflow
    LiChaoTree lctWide(-1LL, numeric_limits<long long>::max(), true);
    lctWide.add_line(0, 42);
    lctWide.add_line(-1, 10);
    assert(lctWide.query(-1) == 11);
    assert(lctWide.query(0) == 10);

    LiChaoTree lctNeg(-3LL, -2LL, true);
    lctNeg.add_line(1, 0);
    lctNeg.add_line(-1, -5);
    assert(lctNeg.query(-3) == -3);
    assert(lctNeg.query(-2) == -3);

    // Overflowing optimum throws std::overflow_error instead of silently wrapping
    LiChaoTree lctOverflow;
    lctOverflow.add_line(numeric_limits<long long>::max(), 1);
    bool threw = false;
    try {
        (void)lctOverflow.query(1);
    } catch (const overflow_error&) {
        threw = true;
    }
    assert(threw);

    // Randomized differential test against O(N) brute-force
    mt19937_64 rng(20261215);
    uniform_int_distribution<long long> slopeDist(-1'000'000'000LL, 1'000'000'000LL);
    uniform_int_distribution<long long> interceptDist(-1'000'000'000'000'000'000LL, 1'000'000'000'000'000'000LL);
    uniform_int_distribution<long long> xDist(-1'000'000'000LL, 1'000'000'000LL);

    for (bool minimize : {true, false}) {
        LiChaoTree tree(-1'000'000'000LL, 1'000'000'000LL, minimize);
        tree.reserve(500);
        vector<pair<long long, long long>> lines;
        for (int step = 0; step < 500; ++step) {
            if (lines.empty() || step % 3 != 0) {
                long long m = slopeDist(rng);
                long long b = interceptDist(rng);
                tree.add_line(m, b);
                lines.emplace_back(m, b);
            } else {
                long long x = xDist(rng);
                __int128 expected = static_cast<__int128>(lines[0].first) * x + lines[0].second;
                for (const auto& [m, b] : lines) {
                    __int128 cur = static_cast<__int128>(m) * x + b;
                    if (minimize ? (cur < expected) : (cur > expected)) {
                        expected = cur;
                    }
                }
                assert(tree.query(x) == static_cast<long long>(expected));
            }
        }
    }

    cout << "LiChaoTree C++20 smoke test passed.\n";
    return 0;
}
