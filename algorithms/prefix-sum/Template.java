import java.util.*;

public class Template {
    static class PrefixSum {
        // 1D Prefix Sum
        public static int[] buildPrefixSum(int[] nums) {
            int n = nums.length;
            int[] prefix = new int[n + 1];
            
            for (int i = 0; i < n; i++) {
                prefix[i + 1] = prefix[i] + nums[i];
            }
            return prefix;
        }
        
        public static int rangeSum(int[] prefix, int left, int right) {
            return prefix[right + 1] - prefix[left];
        }
        
        // 2D Prefix Sum
        public static int[][] build2DPrefixSum(int[][] matrix) {
            if (matrix.length == 0 || matrix[0].length == 0) {
                return new int[0][0];
            }
            int m = matrix.length;
            int n = matrix[0].length;
            int[][] prefix = new int[m + 1][n + 1];
            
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
        
        public static int rangeSum2D(int[][] prefix, int row1, int col1, int row2, int col2) {
            if (prefix.length == 0) {
                throw new IllegalArgumentException("cannot query an empty matrix");
            }
            return prefix[row2 + 1][col2 + 1] - 
                   prefix[row1][col2 + 1] - 
                   prefix[row2 + 1][col1] + 
                   prefix[row1][col1];
        }
        
        // Subarray sum equals K
        public static long subarraySum(int[] nums, int k) {
            Map<Long, Long> prefixCount = new HashMap<>();
            prefixCount.put(0L, 1L);
            
            long count = 0;
            long prefixSum = 0;
            
            for (int num : nums) {
                prefixSum += num;
                if (prefixCount.containsKey(prefixSum - k)) {
                    count += prefixCount.get(prefixSum - k);
                }
                prefixCount.put(prefixSum, prefixCount.getOrDefault(prefixSum, 0L) + 1L);
            }
            return count;
        }
        
        // Subarray sum divisible by K
        public static long subarraysDivByK(int[] nums, int k) {
            if (k == 0) {
                throw new IllegalArgumentException("divisor must be nonzero");
            }
            Map<Long, Long> remainderCount = new HashMap<>();
            remainderCount.put(0L, 1L);
            
            long count = 0;
            long prefixSum = 0;
            
            for (int num : nums) {
                prefixSum += num;
                long remainder = ((prefixSum % k) + k) % k;
                
                if (remainderCount.containsKey(remainder)) {
                    count += remainderCount.get(remainder);
                }
                remainderCount.put(remainder, remainderCount.getOrDefault(remainder, 0L) + 1L);
            }
            return count;
        }
        
        // Continuous subarray sum
        public static boolean checkSubarraySum(int[] nums, int k) {
            Map<Integer, Integer> remainderIndex = new HashMap<>();
            remainderIndex.put(0, -1);
            
            int prefixSum = 0;
            for (int i = 0; i < nums.length; i++) {
                prefixSum += nums[i];
                int remainder = k == 0 ? prefixSum : prefixSum % k;
                
                if (remainderIndex.containsKey(remainder)) {
                    if (i - remainderIndex.get(remainder) > 1) {
                        return true;
                    }
                } else {
                    remainderIndex.put(remainder, i);
                }
            }
            return false;
        }
        
        // Product of array except self
        public static int[] productExceptSelf(int[] nums) {
            int n = nums.length;
            int[] result = new int[n];
            if (n == 0) return result;
            result[0] = 1;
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
        static class NumMatrix {
            private int[][] prefix;
            
            public NumMatrix(int[][] matrix) {
                prefix = build2DPrefixSum(matrix);
            }
            
            public int sumRegion(int row1, int col1, int row2, int col2) {
                return rangeSum2D(prefix, row1, col1, row2, col2);
            }
        }
        
        // Count number of nice subarrays
        public static long numberOfSubarrays(int[] nums, int k) {
            Map<Integer, Long> count = new HashMap<>();
            count.put(0, 1L);
            
            long result = 0;
            int oddCount = 0;
            
            for (int num : nums) {
                if (num % 2 == 1) oddCount++;
                
                if (count.containsKey(oddCount - k)) {
                    result += count.get(oddCount - k);
                }
                count.put(oddCount, count.getOrDefault(oddCount, 0L) + 1L);
            }
            return result;
        }
        
        // Subarray sum with target (returns [start, end] indices)
        public static int[] subarraySumIndices(int[] nums, int target) {
            Map<Integer, Integer> prefixIndex = new HashMap<>();
            prefixIndex.put(0, -1);
            
            int prefixSum = 0;
            for (int i = 0; i < nums.length; i++) {
                prefixSum += nums[i];
                
                if (prefixIndex.containsKey(prefixSum - target)) {
                    return new int[]{prefixIndex.get(prefixSum - target) + 1, i};
                }
                prefixIndex.put(prefixSum, i);
            }
            return new int[0];
        }
        
        // Maximum size subarray sum equals k
        public static int maxSubArrayLen(int[] nums, int k) {
            Map<Integer, Integer> prefixIndex = new HashMap<>();
            prefixIndex.put(0, -1);
            
            int maxLen = 0;
            int prefixSum = 0;
            
            for (int i = 0; i < nums.length; i++) {
                prefixSum += nums[i];
                
                if (prefixIndex.containsKey(prefixSum - k)) {
                    maxLen = Math.max(maxLen, i - prefixIndex.get(prefixSum - k));
                }
                
                if (!prefixIndex.containsKey(prefixSum)) {
                    prefixIndex.put(prefixSum, i);
                }
            }
            return maxLen;
        }
    }
    
    // Common prefix sum problems
    // LeetCode 525: Contiguous Array (findMaxLength)
    public static int findMaxLength(int[] nums) {
        Map<Integer, Integer> map = new HashMap<>();
        map.put(0, -1);
        int maxLen = 0, count = 0;
        for (int i = 0; i < nums.length; i++) {
            count += nums[i] == 1 ? 1 : -1;
            if (map.containsKey(count)) {
                maxLen = Math.max(maxLen, i - map.get(count));
            } else {
                map.put(count, i);
            }
        }
        return maxLen;
    }

    // LeetCode 560: Subarray Sum Equals K
    public static long subarraySum(int[] nums, int k) {
        Map<Long, Long> prefixCount = new HashMap<>();
        prefixCount.put(0L, 1L);
        long count = 0, prefixSum = 0;
        for (int num : nums) {
            prefixSum += num;
            if (prefixCount.containsKey(prefixSum - k)) {
                count += prefixCount.get(prefixSum - k);
            }
            prefixCount.put(prefixSum, prefixCount.getOrDefault(prefixSum, 0L) + 1L);
        }
        return count;
    }
    
    public static void main(String[] args) {
        // Test 1D prefix sum
        int[] nums = {1, 2, 3, 4, 5};
        int[] prefix = PrefixSum.buildPrefixSum(nums);
        System.out.println("Range sum [1, 3]: " + PrefixSum.rangeSum(prefix, 1, 3));
        
        // Test subarray sum equals K
        int[] arr = {1, 1, 1};
        int k = 2;
        System.out.println("Subarrays with sum " + k + ": " + PrefixSum.subarraySum(arr, k));
        
        // Test subarray sum divisible by K
        int[] nums2 = {4, 5, 0, -2, -3, 1};
        int k2 = 5;
        if (PrefixSum.subarraysDivByK(nums2, k2) != 7) {
            throw new AssertionError("mixed-sign array should have seven divisible subarrays");
        }
        for (int[] input : new int[][] { {}, nums2 }) {
            try {
                PrefixSum.subarraysDivByK(input, 0);
                throw new AssertionError("expected IllegalArgumentException for a zero divisor");
            } catch (IllegalArgumentException expected) {
                // Zero is not a divisor, even for an empty array.
            }
        }
        if (PrefixSum.subarraysDivByK(new int[] {2000000000, 2000000000}, 3) != 0) {
            throw new AssertionError("overflow in the prefix sum must not create a false match");
        }
        if (PrefixSum.subarraysDivByK(new int[] {2}, 2147483647) != 0) {
            throw new AssertionError("overflow in the remainder must not create a false match");
        }
        if (PrefixSum.subarraysDivByK(new int[65536], 1) != 2147516416L) {
            throw new AssertionError("Divisible-subarray count exceeds 32 bits");
        }
        System.out.println("Subarrays divisible by " + k2 + ": " + PrefixSum.subarraysDivByK(nums2, k2));
        
        // Test product except self
        int[] nums3 = {1, 2, 3, 4};
        int[] result = PrefixSum.productExceptSelf(nums3);
        System.out.println("Product except self: " + Arrays.toString(result));
        
        // Test 2D prefix sum
        for (int rows : new int[] {0, 1, 2}) {
            int[][] input = new int[rows][0];
            int[][] emptyPrefix = PrefixSum.build2DPrefixSum(input);
            if (emptyPrefix.length != 0) {
                throw new AssertionError("Expected an empty 2D prefix table");
            }
            PrefixSum.NumMatrix emptyMatrix = new PrefixSum.NumMatrix(input);
            try {
                PrefixSum.rangeSum2D(emptyPrefix, 0, 0, 0, 0);
                throw new AssertionError("Expected an empty matrix query to fail");
            } catch (IllegalArgumentException expected) {
                // No cell can be queried.
            }
            try {
                emptyMatrix.sumRegion(0, 0, 0, 0);
                throw new AssertionError("Expected an empty NumMatrix query to fail");
            } catch (IllegalArgumentException expected) {
                // NumMatrix follows the same contract.
            }
        }
        int[][] cell = {{-7}};
        if (PrefixSum.rangeSum2D(PrefixSum.build2DPrefixSum(cell), 0, 0, 0, 0) != -7
                || new PrefixSum.NumMatrix(cell).sumRegion(0, 0, 0, 0) != -7) {
            throw new AssertionError("Single-cell sum should equal the cell");
        }
        int[][] matrix = {
            {3, 0, 1, 4, 2},
            {5, 6, 3, 2, 1},
            {1, 2, 0, 1, 5},
            {4, 1, 0, 1, 7},
            {1, 0, 3, 0, 5}
        };
        int[][] prefix2D = PrefixSum.build2DPrefixSum(matrix);
        if (PrefixSum.rangeSum2D(prefix2D, 2, 1, 4, 3) != 8
                || new PrefixSum.NumMatrix(matrix).sumRegion(2, 1, 4, 3) != 8) {
            throw new AssertionError("Incorrect rectangle sum");
        }
        System.out.println("2D range sum: " + PrefixSum.rangeSum2D(prefix2D, 2, 1, 4, 3));

        // Large all-zero test exceeding Integer.MAX_VALUE (5,000,050,000)
        int[] zeros = new int[100000];
        long expected = 100000L * 100001L / 2L;
        if (PrefixSum.subarraySum(zeros, 0) != expected
                || PrefixSum.subarraysDivByK(zeros, 1) != expected
                || PrefixSum.numberOfSubarrays(zeros, 0) != expected
                || subarraySum(zeros, 0) != expected) {
            throw new AssertionError("Expected " + expected + " subarrays for 100000 zeros");
        }
        System.out.println("Large all-zero subarray count: " + expected);
    }
}
