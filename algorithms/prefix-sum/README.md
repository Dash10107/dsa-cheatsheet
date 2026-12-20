# Prefix Sum

A prefix sum is a technique used in computer science to efficiently calculate the sum of elements within a range or subarray. It involves creating a new array, often called a prefix sum array or cumulative sum array, where each element is the sum of all elements up to that index in the original array.

### 🤔 How it Works

Given an input array, `A`, the prefix sum array, `P`, is constructed as follows:
*   `P[0] = A[0]`
*   `P[1] = A[0] + A[1]`
*   `P[2] = A[0] + A[1] + A[2]`
*   ...and so on.

The general formula is: `P[i] = P[i-1] + A[i]`.

The main advantage of using a prefix sum array is that it allows you to find the sum of any subarray (a range of elements) in constant time, O(1).

To find the sum of elements from index `L` to `R` (inclusive), you can use the precomputed prefix sum array with the following formula:

`Sum(L, R) = P[R] - P[L-1]`

---

### 📖 Applications
*   **Range Sum Queries:** The most direct application.
*   **Subarray Problems:** Finding subarrays with specific properties.
*   **2D Prefix Sums:** Extending the concept to 2D to calculate the sum of a submatrix.
*   **Dynamic Programming:** Can simplify calculations in some DP problems.

---

### ⚠️ Common Pitfalls & Edge Cases

* **Off-by-one indexing:** Without a leading zero, `P[L-1]` is invalid when `L = 0`. Use a prefix array of size `n + 1` with `pref[0] = 0` and construct it using `pref[i+1] = pref[i] + A[i]`. The sum of a 0-based inclusive range `[L, R]` then becomes `pref[R+1] - pref[L]`.

* **Integer overflow:** Summing `10^5` elements of value `10^9` can result in `10^14`, exceeding the 32-bit integer limit. Use `long long` in C++ or `long` in Java for prefix sums.

* **Divisor zero:** The divisible-subarray count requires a nonzero divisor, even for an empty input. To count subarrays whose sum is zero, use the exact-sum helper with target zero instead.

* **Missing hashmap initialization:** When counting subarrays with sum equal to `K`, initialize the frequency map with `{0: 1}` to account for subarrays starting at index `0`. Query the map before updating it to avoid counting empty subarrays when `K = 0`.

* **Double subtraction in 2D prefix sums:** Subtracting the top and left regions removes their overlapping top-left region twice. Add it back once using the inclusion-exclusion principle.
* **Empty matrices:** With zero rows or zero columns, the 2D builder returns an empty table. Construction of `NumMatrix` also succeeds. A rectangle query then raises `ValueError` in Python, `std::invalid_argument` in C++, or `IllegalArgumentException` in Java.

---

## 🔥 LeetCode Problems

### Easy
- [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/)
- [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/)
- [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/)

### Medium
- [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)
- [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/)
- [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/)

### Hard
- [Maximum Sum of 3 Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/)
- [Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/)
- [Path Sum III](https://leetcode.com/problems/path-sum-iii/)

💬 **Discussion**: [LeetCode Prefix Sum Guide](https://leetcode.com/discuss/general-discussion/657507/)
