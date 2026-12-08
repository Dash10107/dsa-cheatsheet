import heapq
from collections import deque


class MinHeap:
    def __init__(self):
        self.heap = []
    
    def push(self, val):
        heapq.heappush(self.heap, val)
    
    def pop(self):
        return heapq.heappop(self.heap) if self.heap else None
    
    def peek(self):
        return self.heap[0] if self.heap else None
    
    def size(self):
        return len(self.heap)
    
    def is_empty(self):
        return len(self.heap) == 0

class MaxHeap:
    def __init__(self):
        self.heap = []
    
    def push(self, val):
        heapq.heappush(self.heap, -val)
    
    def pop(self):
        return -heapq.heappop(self.heap) if self.heap else None
    
    def peek(self):
        return -self.heap[0] if self.heap else None
    
    def size(self):
        return len(self.heap)
    
    def is_empty(self):
        return len(self.heap) == 0

class MedianFinder:
    def __init__(self):
        self.small = []  # max heap
        self.large = []  # min heap
    
    def add_num(self, num):
        if len(self.small) == len(self.large):
            heapq.heappush(self.large, -heapq.heappushpop(self.small, -num))
        else:
            heapq.heappush(self.small, -heapq.heappushpop(self.large, num))
    
    def find_median(self):
        if len(self.small) == len(self.large):
            return (-self.small[0] + self.large[0]) / 2
        else:
            return self.large[0]

# Common heap operations
def find_kth_largest(nums, k):
    """Find the kth largest element in an array (LeetCode 215)."""
    return heapq.nlargest(k, nums)[-1]

def merge_sorted_arrays(arrays):
    """Merge k sorted arrays into one sorted list (LeetCode 23 pattern)."""
    heap = [(arr[0], i, 0) for i, arr in enumerate(arrays) if arr]  # (value, array idx, element idx)
    heapq.heapify(heap)
    result = []
    while heap:
        val, arr_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        if elem_idx + 1 < len(arrays[arr_idx]):
            heapq.heappush(heap, (arrays[arr_idx][elem_idx + 1], arr_idx, elem_idx + 1))
    return result

def top_k_frequent(nums, k):
    """Return the k most frequent elements, most frequent first (LeetCode 347)."""
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    heap = []  # min-heap of (count, num) holding the k most frequent so far
    for num, count in freq.items():
        heapq.heappush(heap, (count, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for _, num in sorted(heap, reverse=True)]

def kth_smallest_in_matrix(matrix, k):
    """Kth smallest element in an n x n matrix with sorted rows and columns (LeetCode 378)."""
    if not matrix or not matrix[0]:
        return -1
    heap = [(row[0], i, 0) for i, row in enumerate(matrix)]  # (value, row, col)
    heapq.heapify(heap)
    for _ in range(k - 1):
        if not heap:
            return -1
        _, row, col = heapq.heappop(heap)
        if col + 1 < len(matrix[row]):
            heapq.heappush(heap, (matrix[row][col + 1], row, col + 1))
    return heap[0][0] if heap else -1

def sliding_window_maximum(nums, k):
    """Maximum of every window of size k, using a monotonic deque (LeetCode 239)."""
    dq = deque()  # indices of nums, values decreasing from front to back
    result = []
    for i, num in enumerate(nums):
        if dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
