import java.util.*;

public class Template {
    // Standard binary search
    public static int binarySearch(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return -1;
    }
    
    // Find first occurrence
    public static int findFirstOccurrence(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        int result = -1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                result = mid;
                right = mid - 1; // Continue searching left
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return result;
    }
    
    // Find last occurrence
    public static int findLastOccurrence(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        int result = -1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                result = mid;
                left = mid + 1; // Continue searching right
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return result;
    }
    
    // Search insert position
    public static int searchInsertPosition(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                return mid;
            } else if (arr[mid] < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return left;
    }
    
    // Search in rotated array. Assumes distinct values (LeetCode 33): with duplicates,
    // arr[left] <= arr[mid] can't tell which half is sorted (see LeetCode 81).
    public static int searchRotatedArray(int[] arr, int target) {
        int left = 0, right = arr.length - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] == target) {
                return mid;
            }
            
            // Check which half is sorted
            if (arr[left] <= arr[mid]) { // Left half is sorted
                if (arr[left] <= target && target < arr[mid]) {
                    right = mid - 1;
                } else {
                    left = mid + 1;
                }
            } else { // Right half is sorted
                if (arr[mid] < target && target <= arr[right]) {
                    left = mid + 1;
                } else {
                    right = mid - 1;
                }
            }
        }
        return -1;
    }
    
    // Find minimum in rotated array. Assumes distinct values (LeetCode 153); with duplicates,
    // arr[mid] == arr[right] needs right-- instead (LeetCode 154).
    public static int findMinimumRotated(int[] arr) {
        int left = 0, right = arr.length - 1;
        
        while (left < right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] > arr[right]) {
                left = mid + 1;
            } else {
                right = mid;
            }
        }
        return arr[left];
    }
    
    // Find peak element
    public static int findPeakElement(int[] arr) {
        int left = 0, right = arr.length - 1;
        
        while (left < right) {
            int mid = left + (right - left) / 2;
            
            if (arr[mid] > arr[mid + 1]) {
                right = mid;
            } else {
                left = mid + 1;
            }
        }
        return left;
    }
    
    // Search in 2D matrix: each row sorted, and each row's first value greater than the previous
    // row's last, so the matrix reads as one sorted array (LeetCode 74)
    public static boolean search2DMatrix(int[][] matrix, int target) {
        if (matrix.length == 0 || matrix[0].length == 0) return false;
        
        int rows = matrix.length;
        int cols = matrix[0].length;
        int left = 0, right = rows * cols - 1;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            int midValue = matrix[mid / cols][mid % cols];
            
            if (midValue == target) {
                return true;
            } else if (midValue < target) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return false;
    }
    
    // Square root using binary search
    public static int sqrtBinarySearch(int x) {
        if (x < 2) return x;
        
        int left = 2, right = x / 2;
        
        while (left <= right) {
            int mid = left + (right - left) / 2;
            long square = (long) mid * mid;
            
            if (square == x) {
                return mid;
            } else if (square < x) {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        return right;
    }
    
    // Find k closest elements
    public static List<Integer> findClosestElements(int[] arr, int k, int x) {
        int left = 0, right = arr.length - k;
        
        while (left < right) {
            int mid = left + (right - left) / 2;
            
            // long: x - arr[mid] overflows int when the values are far apart
            if ((long) x - arr[mid] > (long) arr[mid + k] - x) {
                left = mid + 1;
            } else {
                right = mid;
            }
        }
        
        List<Integer> result = new ArrayList<>();
        for (int i = left; i < left + k; i++) {
            result.add(arr[i]);
        }
        return result;
    }
    
    // Common binary search problems
    public static int findKthSmallest(int[][] matrix, int k) {
        int n = matrix.length;
        int left = matrix[0][0], right = matrix[n - 1][n - 1];
        while (left < right) {
            // long: right - left overflows int when the values span more than Integer.MAX_VALUE,
            // which made mid jump outside [left, right] and the loop never end
            int mid = (int) (left + ((long) right - left) / 2);
            int count = 0, j = n - 1;
            for (int i = 0; i < n; i++) {
                while (j >= 0 && matrix[i][j] > mid) j--;
                count += (j + 1);
            }
            if (count < k) left = mid + 1;
            else right = mid;
        }
        return left;
    }

    public static double findMedianSortedArrays(int[] nums1, int[] nums2) {
        // Without this, two empty arrays fall through to the sentinels and return -0.5.
        if (nums1.length + nums2.length == 0) {
            throw new IllegalArgumentException("median of two empty arrays is undefined");
        }
        if (nums1.length > nums2.length) return findMedianSortedArrays(nums2, nums1);
        int m = nums1.length, n = nums2.length;
        int left = 0, right = m;
        while (left <= right) {
            int i = (left + right) / 2;
            int j = (m + n + 1) / 2 - i;
            int maxLeftA = (i == 0) ? Integer.MIN_VALUE : nums1[i - 1];
            int minRightA = (i == m) ? Integer.MAX_VALUE : nums1[i];
            int maxLeftB = (j == 0) ? Integer.MIN_VALUE : nums2[j - 1];
            int minRightB = (j == n) ? Integer.MAX_VALUE : nums2[j];
            if (maxLeftA <= minRightB && maxLeftB <= minRightA) {
                if ((m + n) % 2 == 0) {
                    // add as double: two large ints would overflow before the division
                    return ((double) Math.max(maxLeftA, maxLeftB) + Math.min(minRightA, minRightB)) / 2.0;
                } else {
                    return Math.max(maxLeftA, maxLeftB);
                }
            } else if (maxLeftA > minRightB) {
                right = i - 1;
            } else {
                left = i + 1;
            }
        }
        return 0.0;
    }

    private static void check(boolean cond, String msg) {
        if (!cond) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        int max = Integer.MAX_VALUE, min = Integer.MIN_VALUE;

        // binarySearch: found, not found, empty, single, negatives, duplicates
        int[] sorted = {-9, -4, 0, 3, 3, 3, 8};
        check(binarySearch(sorted, -9) == 0 && binarySearch(sorted, 8) == 6, "binarySearch ends");
        check(sorted[binarySearch(sorted, 3)] == 3, "binarySearch finds a duplicate value");
        check(binarySearch(sorted, 5) == -1 && binarySearch(sorted, -10) == -1, "binarySearch missing");
        check(binarySearch(new int[]{}, 1) == -1, "binarySearch on empty array");
        check(binarySearch(new int[]{4}, 4) == 0 && binarySearch(new int[]{4}, 5) == -1, "single");

        // first / last occurrence and insert position
        check(findFirstOccurrence(sorted, 3) == 3 && findLastOccurrence(sorted, 3) == 5, "duplicates");
        check(findFirstOccurrence(sorted, 7) == -1 && findLastOccurrence(sorted, 7) == -1, "missing");
        check(findFirstOccurrence(new int[]{}, 1) == -1 && findLastOccurrence(new int[]{}, 1) == -1,
            "occurrence on empty array");
        check(findFirstOccurrence(new int[]{2, 2, 2}, 2) == 0, "first occurrence, all equal");
        check(findLastOccurrence(new int[]{2, 2, 2}, 2) == 2, "last occurrence, all equal");
        check(searchInsertPosition(sorted, -20) == 0 && searchInsertPosition(sorted, 20) == 7,
            "insert position before and after every element");
        check(searchInsertPosition(sorted, 1) == 3, "insert position between values");
        // With duplicates it returns some matching index, not necessarily the first.
        check(sorted[searchInsertPosition(sorted, 3)] == 3, "insert position of a present value");
        check(searchInsertPosition(new int[]{}, 5) == 0, "insert position in empty array");

        // rotated arrays (distinct values)
        int[] rotatedDistinct = {4, 5, 6, 7, -2, 0, 2};
        check(searchRotatedArray(rotatedDistinct, -2) == 4, "rotated search, right half");
        check(searchRotatedArray(rotatedDistinct, 5) == 1, "rotated search, left half");
        check(searchRotatedArray(rotatedDistinct, 3) == -1, "rotated search, missing");
        check(searchRotatedArray(new int[]{}, 1) == -1, "rotated search on empty array");
        check(searchRotatedArray(new int[]{1, 2, 3}, 3) == 2, "rotated search, not rotated");
        check(findMinimumRotated(rotatedDistinct) == -2, "minimum of rotated array");
        check(findMinimumRotated(new int[]{1, 2, 3}) == 1, "minimum of unrotated array");
        check(findMinimumRotated(new int[]{-5}) == -5, "minimum of single element");

        // peak element: any index whose neighbours are smaller
        check(findPeakElement(new int[]{1, 2, 3, 1}) == 2, "peak in the middle");
        check(findPeakElement(new int[]{5, 4, 3}) == 0 && findPeakElement(new int[]{1, 2}) == 1,
            "peak at either end");
        check(findPeakElement(new int[]{-3}) == 0, "peak of single element");

        // 2D matrix: rows sorted and each row starts after the previous one ends
        int[][] grid = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};
        for (int[] row : grid) {
            for (int value : row) check(search2DMatrix(grid, value), "2D search finds " + value);
        }
        check(!search2DMatrix(grid, 13) && !search2DMatrix(grid, 0) && !search2DMatrix(grid, 61),
            "2D search, missing values");
        check(!search2DMatrix(new int[][]{}, 1) && !search2DMatrix(new int[][]{{}}, 1), "empty 2D");

        // integer square root
        check(sqrtBinarySearch(0) == 0 && sqrtBinarySearch(1) == 1, "sqrt of 0 and 1");
        check(sqrtBinarySearch(8) == 2 && sqrtBinarySearch(16) == 4, "sqrt rounds down");
        check(sqrtBinarySearch(max) == 46340, "sqrt of Integer.MAX_VALUE");

        // k closest elements
        check(findClosestElements(new int[]{1, 2, 3, 4, 5}, 4, 3).equals(Arrays.asList(1, 2, 3, 4)),
            "k closest, tie goes to the smaller value");
        check(findClosestElements(new int[]{-8, -3, 0, 6}, 2, -100).equals(Arrays.asList(-8, -3)),
            "k closest, x below every element");
        check(findClosestElements(new int[]{min, 0, max}, 1, 0).equals(Arrays.asList(0)),
            "k closest with extreme values must not overflow");

        // k-th smallest in a sorted matrix
        int[][] sortedMatrix = {{1, 5, 9}, {10, 11, 13}, {12, 13, 15}};
        check(findKthSmallest(sortedMatrix, 8) == 13 && findKthSmallest(sortedMatrix, 1) == 1,
            "k-th smallest");
        check(findKthSmallest(new int[][]{{-5, -3}, {-1, 0}}, 2) == -3, "k-th smallest, negatives");
        check(findKthSmallest(new int[][]{{-2000000000, 0}, {0, 2000000000}}, 4) == 2000000000,
            "k-th smallest when max - min overflows int");

        // median of two sorted arrays
        check(findMedianSortedArrays(new int[]{1, 3}, new int[]{2}) == 2.0, "median, odd total");
        check(findMedianSortedArrays(new int[]{1, 2}, new int[]{3, 4}) == 2.5, "median, even total");
        check(findMedianSortedArrays(new int[]{}, new int[]{-5}) == -5.0, "median, one array empty");
        check(findMedianSortedArrays(new int[]{max}, new int[]{max}) == max, "median must not overflow");
        check(findMedianSortedArrays(new int[]{min}, new int[]{min}) == min, "median, two minimums");
        boolean rejected = false;
        try {
            findMedianSortedArrays(new int[]{}, new int[]{});
        } catch (IllegalArgumentException expected) {
            rejected = true;
        }
        check(rejected, "median of two empty arrays is undefined and must be rejected");

        // Test standard binary search
        int[] arr = {1, 3, 5, 7, 9, 11, 13};
        int target = 7;
        System.out.println("Binary search for " + target + ": " + binarySearch(arr, target));
        
        // Test first occurrence
        int[] arr2 = {1, 2, 2, 2, 3, 4, 5};
        target = 2;
        System.out.println("First occurrence of " + target + ": " + findFirstOccurrence(arr2, target));
        
        // Test last occurrence
        System.out.println("Last occurrence of " + target + ": " + findLastOccurrence(arr2, target));
        
        // Test search insert position
        int[] arr3 = {1, 3, 5, 6};
        target = 4;
        System.out.println("Insert position for " + target + ": " + searchInsertPosition(arr3, target));
        
        // Test rotated array search
        int[] rotated = {4, 5, 6, 7, 0, 1, 2};
        target = 0;
        System.out.println("Search in rotated array for " + target + ": " + searchRotatedArray(rotated, target));
        
        // Test find minimum in rotated array
        System.out.println("Minimum in rotated array: " + findMinimumRotated(rotated));
        
        // Test find peak element
        int[] peak = {1, 2, 3, 1};
        System.out.println("Peak element index: " + findPeakElement(peak));
        
        // Test 2D matrix search
        int[][] matrix = {
            {1, 3, 5, 7},
            {10, 11, 16, 20},
            {23, 30, 34, 60}
        };
        target = 11;
        System.out.println("Search in 2D matrix for " + target + ": " + search2DMatrix(matrix, target));
        
        // Test square root
        int x = 8;
        System.out.println("Square root of " + x + ": " + sqrtBinarySearch(x));
    }
}
