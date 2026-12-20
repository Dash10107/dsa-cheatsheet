#include <cassert>
#include <stdexcept>
#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class PrefixSum {
public:
    // 1D Prefix Sum
    vector<int> buildPrefixSum(vector<int>& nums) {
        int n = nums.size();
        vector<int> prefix(n + 1, 0);
        
        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }
        return prefix;
    }
    
    int rangeSum(vector<int>& prefix, int left, int right) {
        return prefix[right + 1] - prefix[left];
    }
    // 1D Prefix Sum (64-bit)
    vector<long long> buildPrefixSum(vector<long long>& nums) {
        int n = nums.size();
        vector<long long> prefix(n + 1, 0);

        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }
        return prefix;
    }

    long long rangeSum(vector<long long>& prefix, int left, int right) {
        return prefix[right + 1] - prefix[left];
    }
    
    // 2D Prefix Sum
    static vector<vector<int>> build2DPrefixSum(vector<vector<int>>& matrix) {
        if (matrix.empty() || matrix[0].empty()) {
            return {};
        }
        int m = matrix.size();
        int n = matrix[0].size();
        vector<vector<int>> prefix(m + 1, vector<int>(n + 1, 0));
        
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                prefix[i][j] = matrix[i - 1][j - 1] + 
                              prefix[i - 1][j] + 
                              prefix[i][j - 1] - 
                              prefix[i - 1][j - 1];
            }
        }
        return prefix;
    }
    
    static int rangeSum2D(vector<vector<int>>& prefix, int row1, int col1, int row2, int col2) {
        if (prefix.empty()) {
            throw invalid_argument("cannot query an empty matrix");
        }
        return prefix[row2 + 1][col2 + 1] - 
               prefix[row1][col2 + 1] - 
               prefix[row2 + 1][col1] + 
               prefix[row1][col1];
    }
    
    // Subarray sum equals K
    long long subarraySum(vector<int>& nums, int k) {
        unordered_map<long long, long long> prefixCount;
        prefixCount[0] = 1;
        
        long long count = 0;
        long long prefixSum = 0;
        
        for (int num : nums) {
            prefixSum += num;
            if (prefixCount.find(prefixSum - k) != prefixCount.end()) {
                count += prefixCount[prefixSum - k];
            }
            prefixCount[prefixSum]++;
        }
        return count;
    }
    
    // Subarray sum divisible by K
    long long subarraysDivByK(vector<int>& nums, int k) {
        if (k == 0) {
            throw invalid_argument("divisor must be nonzero");
        }
        unordered_map<long long, long long> remainderCount;
        remainderCount[0] = 1;
        
        long long count = 0;
        long long prefixSum = 0;
        
        for (int num : nums) {
            prefixSum += num;
            long long remainder = ((prefixSum % k) + k) % k;
            
            if (remainderCount.find(remainder) != remainderCount.end()) {
                count += remainderCount[remainder];
            }
            remainderCount[remainder]++;
        }
        return count;
    }
    
    // Continuous subarray sum
    bool checkSubarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> remainderIndex;
        remainderIndex[0] = -1;
        
        int prefixSum = 0;
        for (int i = 0; i < nums.size(); i++) {
            prefixSum += nums[i];
            int remainder = k == 0 ? prefixSum : prefixSum % k;
            
            if (remainderIndex.find(remainder) != remainderIndex.end()) {
                if (i - remainderIndex[remainder] > 1) {
                    return true;
                }
            } else {
                remainderIndex[remainder] = i;
            }
        }
        return false;
    }
    
    // Product of array except self
    vector<int> productExceptSelf(vector<int>& nums) {
        int n = nums.size();
        vector<int> result(n, 1);
        
        // Left pass
        for (int i = 1; i < n; i++) {
            result[i] = result[i - 1] * nums[i - 1];
        }
        
        // Right pass
        int rightProduct = 1;
        for (int i = n - 1; i >= 0; i--) {
            result[i] *= rightProduct;
            rightProduct *= nums[i];
        }
        return result;
    }
    
    // Range sum query 2D
    class NumMatrix {
    private:
        vector<vector<int>> prefix;
        
    public:
        NumMatrix(vector<vector<int>>& matrix) : prefix(build2DPrefixSum(matrix)) {}
        
        int sumRegion(int row1, int col1, int row2, int col2) {
            return rangeSum2D(prefix, row1, col1, row2, col2);
        }
    };
    
    // Count number of nice subarrays
    long long numberOfSubarrays(vector<int>& nums, int k) {
        unordered_map<int, long long> count;
        count[0] = 1;
        
        long long result = 0;
        int oddCount = 0;
        
        for (int num : nums) {
            if (num % 2 == 1) oddCount++;
            
            if (count.find(oddCount - k) != count.end()) {
                result += count[oddCount - k];
            }
            count[oddCount]++;
        }
        return result;
    }
    
    // Subarray sum with target (returns [start, end] indices)
    vector<int> subarraySumIndices(vector<int>& nums, int target) {
        unordered_map<int, int> prefixIndex;
        prefixIndex[0] = -1;
        
        int prefixSum = 0;
        for (int i = 0; i < nums.size(); i++) {
            prefixSum += nums[i];
            
            if (prefixIndex.find(prefixSum - target) != prefixIndex.end()) {
                return {prefixIndex[prefixSum - target] + 1, i};
            }
            prefixIndex[prefixSum] = i;
        }
        return {};
    }
    
    // Maximum size subarray sum equals k
    int maxSubArrayLen(vector<int>& nums, int k) {
        unordered_map<int, int> prefixIndex;
        prefixIndex[0] = -1;
        
        int maxLen = 0;
        int prefixSum = 0;
        
        for (int i = 0; i < nums.size(); i++) {
            prefixSum += nums[i];
            
            if (prefixIndex.find(prefixSum - k) != prefixIndex.end()) {
                maxLen = max(maxLen, i - prefixIndex[prefixSum - k]);
            }
            
            if (prefixIndex.find(prefixSum) == prefixIndex.end()) {
                prefixIndex[prefixSum] = i;
            }
        }
        return maxLen;
    }
};

// Common prefix sum problems
// LeetCode 525: Contiguous Array (findMaxLength)
int findMaxLength(vector<int>& nums) {
    unordered_map<int, int> map;
    map[0] = -1;
    int maxLen = 0, count = 0;
    for (int i = 0; i < nums.size(); i++) {
        count += nums[i] == 1 ? 1 : -1;
        if (map.count(count)) {
            maxLen = max(maxLen, i - map[count]);
        } else {
            map[count] = i;
        }
    }
    return maxLen;
}

// LeetCode 560: Subarray Sum Equals K
long long subarraySum(vector<int>& nums, int k) {
    unordered_map<long long, long long> prefixCount;
    prefixCount[0] = 1;
    long long count = 0, prefixSum = 0;
    for (int num : nums) {
        prefixSum += num;
        if (prefixCount.count(prefixSum - k)) {
            count += prefixCount[prefixSum - k];
        }
        prefixCount[prefixSum]++;
    }
    return count;
}

inline void checkLargeDivisibleSubarrayCount([[maybe_unused]] PrefixSum& ps) {
#ifndef NDEBUG
    vector<int> zeros(65536);
    assert(ps.subarraysDivByK(zeros, 1) == 2147516416LL);
#endif
}

int main() {
    PrefixSum ps;
    
    // Test 1D prefix sum
    vector<int> nums = {1, 2, 3, 4, 5};
    vector<int> prefix = ps.buildPrefixSum(nums);
    cout << "Range sum [1, 3]: " << ps.rangeSum(prefix, 1, 3) << endl;
    
    // Test subarray sum equals K
    vector<int> arr = {1, 1, 1};
    int k = 2;
    cout << "Subarrays with sum " << k << ": " << ps.subarraySum(arr, k) << endl;
    
    // Test subarray sum divisible by K
    vector<int> nums2 = {4, 5, 0, -2, -3, 1};
    int k2 = 5;
    assert(ps.subarraysDivByK(nums2, k2) == 7);
    vector<int> empty;
    for (auto* input : {&empty, &nums2}) {
        try {
            ps.subarraysDivByK(*input, 0);
            assert(false && "expected invalid_argument for a zero divisor");
        } catch (const invalid_argument&) {
        }
    }
    vector<int> bigSum = {2000000000, 2000000000};
    assert(ps.subarraysDivByK(bigSum, 3) == 0);
    vector<int> single = {2};
    assert(ps.subarraysDivByK(single, 2147483647) == 0);
    checkLargeDivisibleSubarrayCount(ps);
    cout << "Subarrays divisible by " << k2 << ": " << ps.subarraysDivByK(nums2, k2) << endl;
    
    // Test product except self
    vector<int> nums3 = {1, 2, 3, 4};
    vector<int> result = ps.productExceptSelf(nums3);
    cout << "Product except self: ";
    for (int val : result) cout << val << " ";
    cout << endl;
    
    // Test 2D prefix sum
    for (int rows : {1, 2, 0}) {
        vector<vector<int>> input(rows);
        auto emptyPrefix = ps.build2DPrefixSum(input);
        if (!emptyPrefix.empty()) {
            cerr << "Expected an empty 2D prefix table\n";
            return 1;
        }
        PrefixSum::NumMatrix emptyMatrix(input);
        try {
            ps.rangeSum2D(emptyPrefix, 0, 0, 0, 0);
            return 1;
        } catch (const invalid_argument&) {
        }
        try {
            emptyMatrix.sumRegion(0, 0, 0, 0);
            return 1;
        } catch (const invalid_argument&) {
        }
    }
    vector<vector<int>> cell = {{-7}};
    auto singlePrefix = ps.build2DPrefixSum(cell);
    assert(ps.rangeSum2D(singlePrefix, 0, 0, 0, 0) == -7);
    assert(PrefixSum::NumMatrix(cell).sumRegion(0, 0, 0, 0) == -7);
    vector<vector<int>> matrix = {
        {3, 0, 1, 4, 2},
        {5, 6, 3, 2, 1},
        {1, 2, 0, 1, 5},
        {4, 1, 0, 1, 7},
        {1, 0, 3, 0, 5}
    };
    auto prefix2D = ps.build2DPrefixSum(matrix);
    assert(ps.rangeSum2D(prefix2D, 2, 1, 4, 3) == 8);
    assert(PrefixSum::NumMatrix(matrix).sumRegion(2, 1, 4, 3) == 8);
    cout << "2D range sum: " << ps.rangeSum2D(prefix2D, 2, 1, 4, 3) << endl;

    // Large all-zero test exceeding 32-bit int max (5,000,050,000)
    vector<int> zeros(100000, 0);
    long long expected = 100000LL * 100001LL / 2;
    if (ps.subarraySum(zeros, 0) != expected
            || ps.subarraysDivByK(zeros, 1) != expected
            || ps.numberOfSubarrays(zeros, 0) != expected
            || subarraySum(zeros, 0) != expected) {
        cerr << "Large all-zero test failed\n";
        return 1;
    }
    cout << "Large all-zero subarray count: " << expected << endl;
    
    return 0;
}
