#include <cassert>
#include <functional>
#include <iostream>
#include <queue>
#include <set>
#include <utility>
#include <vector>

using namespace std;

// Sliding Window Median & L1 Cost in O(N log K) using two balanced multisets.
class SlidingMedianWindow {
    multiset<long long> low_, high_;
    long long lowSum_ = 0, highSum_ = 0;

    void rebalance() {
        while (low_.size() > high_.size() + 1) {
            auto it = prev(low_.end());
            long long v = *it;
            low_.erase(it);
            lowSum_ -= v;
            high_.insert(v);
            highSum_ += v;
        }
        while (low_.size() < high_.size()) {
            auto it = high_.begin();
            long long v = *it;
            high_.erase(it);
            highSum_ -= v;
            low_.insert(v);
            lowSum_ += v;
        }
    }

public:
    void add(long long val) {
        if (low_.empty() || val <= *prev(low_.end())) {
            low_.insert(val);
            lowSum_ += val;
        } else {
            high_.insert(val);
            highSum_ += val;
        }
        rebalance();
    }

    void remove(long long val) {
        auto it = low_.find(val);
        if (it != low_.end()) {
            low_.erase(it);
            lowSum_ -= val;
        } else {
            auto hit = high_.find(val);
            assert(hit != high_.end());
            high_.erase(hit);
            highSum_ -= val;
        }
        rebalance();
    }

    long long lowerMedian() const { return *prev(low_.end()); }

    long long minL1Cost() const {
        long long med = lowerMedian();
        return (med * static_cast<long long>(low_.size()) - lowSum_) +
               (highSum_ - med * static_cast<long long>(high_.size()));
    }
};

// Sliding Window MEX in O(N log K).
vector<int> slidingWindowMex(const vector<int>& nums, int k) {
    int n = static_cast<int>(nums.size());
    if (k <= 0 || k > n) return {};
    vector<int> freq(k + 1, 0);
    priority_queue<int, vector<int>, greater<int>> missing;
    for (int v = 0; v <= k; ++v) missing.push(v);

    vector<int> ans;
    ans.reserve(n - k + 1);
    for (int i = 0; i < n; ++i) {
        if (0 <= nums[i] && nums[i] <= k) ++freq[nums[i]];
        if (i >= k) {
            int old = nums[i - k];
            if (0 <= old && old <= k && --freq[old] == 0) missing.push(old);
        }
        if (i >= k - 1) {
            while (freq[missing.top()] > 0) missing.pop();
            ans.push_back(missing.top());
        }
    }
    return ans;
}

int main() {
    vector<long long> nums = {2, 4, 3, 5, 8, 1, 2, 1};
    SlidingMedianWindow win;
    vector<long long> meds, costs;
    for (size_t i = 0; i < nums.size(); ++i) {
        win.add(nums[i]);
        if (i >= 3) win.remove(nums[i - 3]);
        if (i >= 2) {
            meds.push_back(win.lowerMedian());
            costs.push_back(win.minL1Cost());
        }
    }
    assert(meds == (vector<long long>{3, 4, 5, 5, 2, 1}));
    assert(costs == (vector<long long>{2, 2, 5, 7, 7, 1}));
    assert(slidingWindowMex({0, 2, 1, 0, 3}, 3) == (vector<int>{3, 3, 2}));
    cout << "Advanced sliding window C++20 smoke test passed.\n";
    return 0;
}
