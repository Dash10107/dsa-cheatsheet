#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

// Flat-pool lowercase ASCII Prefix Trie with multiplicity and erase support.
class Trie {
    struct Node {
        array<int, 26> next;
        int prefix_count = 0;
        int word_count = 0;
        Node() { next.fill(-1); }
    };

    vector<Node> nodes{1};

public:
    void insert(const string& word) {
        int u = 0;
        nodes[u].prefix_count++;
        for (char ch : word) {
            int c = ch - 'a';
            if (nodes[u].next[c] == -1) {
                nodes[u].next[c] = static_cast<int>(nodes.size());
                nodes.emplace_back();
            }
            u = nodes[u].next[c];
            nodes[u].prefix_count++;
        }
        nodes[u].word_count++;
    }

    int countWordsEqualTo(const string& word) const {
        int u = 0;
        for (char ch : word) {
            int c = ch - 'a';
            if (nodes[u].next[c] == -1) return 0;
            u = nodes[u].next[c];
        }
        return nodes[u].word_count;
    }

    int countWordsStartingWith(const string& prefix) const {
        int u = 0;
        for (char ch : prefix) {
            int c = ch - 'a';
            if (nodes[u].next[c] == -1) return 0;
            u = nodes[u].next[c];
        }
        return nodes[u].prefix_count;
    }

    bool search(const string& word) const { return countWordsEqualTo(word) > 0; }
    bool startsWith(const string& prefix) const { return countWordsStartingWith(prefix) > 0; }

    bool erase(const string& word) {
        if (!search(word)) return false;
        int u = 0;
        nodes[u].prefix_count--;
        for (char ch : word) {
            u = nodes[u].next[ch - 'a'];
            nodes[u].prefix_count--;
        }
        nodes[u].word_count--;
        return true;
    }
};

// Flat-pool Binary XOR Trie with O(B) insert, count-based remove, max/min XOR,
// and count of elements y with (val ^ y) < limit.
class BinaryXorTrie {
    int max_bit_;
    vector<array<int, 2>> nxt_;
    vector<int> cnt_;

    int newNode() {
        nxt_.push_back({-1, -1});
        cnt_.push_back(0);
        return static_cast<int>(cnt_.size()) - 1;
    }

public:
    explicit BinaryXorTrie(int max_bit = 30) : max_bit_(max_bit) {
        newNode();
    }

    int size() const { return cnt_[0]; }

    void insert(uint64_t val) {
        int u = 0;
        cnt_[u]++;
        for (int bit = max_bit_; bit >= 0; --bit) {
            int b = static_cast<int>((val >> bit) & 1ULL);
            if (nxt_[u][b] == -1) {
                int created = newNode();
                nxt_[u][b] = created;
            }
            u = nxt_[u][b];
            cnt_[u]++;
        }
    }

    void remove(uint64_t val) {
        int u = 0;
        cnt_[u]--;
        for (int bit = max_bit_; bit >= 0; --bit) {
            int b = static_cast<int>((val >> bit) & 1ULL);
            u = nxt_[u][b];
            cnt_[u]--;
        }
    }

    uint64_t maxXor(uint64_t val) const {
        assert(cnt_[0] > 0);
        int u = 0;
        uint64_t ans = 0;
        for (int bit = max_bit_; bit >= 0; --bit) {
            int b = static_cast<int>((val >> bit) & 1ULL);
            int want = nxt_[u][b ^ 1];
            if (want != -1 && cnt_[want] > 0) {
                ans |= (1ULL << bit);
                u = want;
            } else {
                u = nxt_[u][b];
            }
        }
        return ans;
    }

    uint64_t minXor(uint64_t val) const {
        assert(cnt_[0] > 0);
        int u = 0;
        uint64_t ans = 0;
        for (int bit = max_bit_; bit >= 0; --bit) {
            int b = static_cast<int>((val >> bit) & 1ULL);
            int same = nxt_[u][b];
            if (same != -1 && cnt_[same] > 0) {
                u = same;
            } else {
                ans |= (1ULL << bit);
                u = nxt_[u][b ^ 1];
            }
        }
        return ans;
    }

    int countXorLessThan(uint64_t val, uint64_t limit) const {
        if (limit == 0 || cnt_[0] == 0) return 0;
        int u = 0;
        int total = 0;
        for (int bit = max_bit_; bit >= 0 && u != -1 && cnt_[u] > 0; --bit) {
            int vb = static_cast<int>((val >> bit) & 1ULL);
            int lb = static_cast<int>((limit >> bit) & 1ULL);
            if (lb == 1) {
                int same = nxt_[u][vb];
                if (same != -1) total += cnt_[same];
                u = nxt_[u][vb ^ 1];
            } else {
                u = nxt_[u][vb];
            }
        }
        return total;
    }
};

int main() {
    Trie trie;
    trie.insert("apple");
    trie.insert("app");
    trie.insert("app");
    assert(trie.countWordsEqualTo("app") == 2);
    assert(trie.countWordsStartingWith("app") == 3);
    assert(trie.erase("app"));
    assert(trie.countWordsEqualTo("app") == 1);

    BinaryXorTrie xt(20);
    for (uint64_t v : {3ULL, 10ULL, 5ULL, 25ULL, 2ULL, 8ULL}) {
        xt.insert(v);
    }
    assert(xt.maxXor(5) == 28);
    assert(xt.minXor(6) == 3);
    assert(xt.countXorLessThan(5, 10) == 3); // 5^3=6, 5^5=0, 5^2=7
    xt.remove(25);
    assert(xt.maxXor(5) == 15);

    cout << "Trie & BinaryXorTrie C++20 smoke test passed.\n";
    return 0;
}
