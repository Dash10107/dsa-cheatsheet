import java.util.*;

public class HeapTest {
    private static void check(boolean value) {
        if (!value) throw new AssertionError();
    }

    public static void main(String[] args) {
        testHeaps();
        testMedianFinder();
        testTopK();
        testMerge();
        testMatrixAndWindow();
    }

    private static void testHeaps() {
        Template.MinHeap min = new Template.MinHeap();
        Template.MaxHeap max = new Template.MaxHeap();
        check(min.empty() && min.size() == 0 && min.peek() == -1 && min.pop() == -1);
        check(max.empty() && max.size() == 0 && max.peek() == -1 && max.pop() == -1);

        min.push(7);
        max.push(7);
        check(min.peek() == 7 && min.pop() == 7 && min.empty());
        check(max.peek() == 7 && max.pop() == 7 && max.empty());

        for (int value : new int[]{0, Integer.MAX_VALUE, -5, Integer.MIN_VALUE, -5}) {
            min.push(value);
            max.push(value);
        }
        for (int value : new int[]{Integer.MIN_VALUE, -5, -5, 0, Integer.MAX_VALUE}) check(min.pop() == value);
        for (int value : new int[]{Integer.MAX_VALUE, 0, -5, -5, Integer.MIN_VALUE}) check(max.pop() == value);

        // Compare random operations with PriorityQueue.
        Random random = new Random(42);
        PriorityQueue<Integer> expectedMin = new PriorityQueue<>();
        PriorityQueue<Integer> expectedMax = new PriorityQueue<>(Comparator.reverseOrder());
        for (int i = 0; i < 2000; i++) {
            if (expectedMin.isEmpty() || random.nextInt(5) < 3) {
                int value = random.nextInt(41) - 20;
                min.push(value);
                max.push(value);
                expectedMin.offer(value);
                expectedMax.offer(value);
            } else {
                check(min.pop() == expectedMin.poll() && max.pop() == expectedMax.poll());
            }
            check(min.size() == expectedMin.size() && max.size() == expectedMax.size());
            if (!expectedMin.isEmpty()) {
                check(min.peek() == expectedMin.peek() && max.peek() == expectedMax.peek());
            }
        }
    }

    private static void testMedianFinder() {
        Template.MedianFinder median = new Template.MedianFinder();
        Random random = new Random(7);
        List<Integer> values = new ArrayList<>();
        for (int i = 0; i < 300; i++) {
            int value = random.nextInt(101) - 50;
            median.addNum(value);
            values.add(value);
            Collections.sort(values);
            int middle = values.size() / 2;
            double expected = values.size() % 2 == 1
                ? values.get(middle)
                : (values.get(middle - 1) + values.get(middle)) / 2.0;
            check(median.findMedian() == expected);
        }

        // The sum of the two middle values does not fit in an int.
        Template.MedianFinder large = new Template.MedianFinder();
        large.addNum(Integer.MAX_VALUE);
        check(large.findMedian() == Integer.MAX_VALUE);
        large.addNum(Integer.MAX_VALUE);
        check(large.findMedian() == Integer.MAX_VALUE);
        Template.MedianFinder small = new Template.MedianFinder();
        small.addNum(Integer.MIN_VALUE);
        small.addNum(Integer.MIN_VALUE);
        check(small.findMedian() == Integer.MIN_VALUE);
    }

    private static void testTopK() {
        check(Template.findKthLargest(new int[]{4}, 1) == 4);
        check(Template.findKthLargest(new int[]{3, 2, 3, 1, 2, 4, 5, 5, 6}, 4) == 4);
        int[] negatives = {-1, -7, -3, -3};
        check(Template.findKthLargest(negatives, 1) == -1);
        check(Template.findKthLargest(negatives, negatives.length) == -7);

        check(Arrays.equals(Template.topKFrequent(new int[]{9}, 1), new int[]{9}));
        check(Arrays.equals(Template.topKFrequent(new int[]{-1, 2, -1, 3, 2, -1}, 3), new int[]{-1, 2, 3}));
        check(Template.topKFrequent(new int[]{}, 0).length == 0);
    }

    private static void testMerge() {
        check(Template.mergeSortedArrays(new int[][]{}).length == 0);
        check(Template.mergeSortedArrays(new int[][]{{}, {}}).length == 0);
        check(Arrays.equals(Template.mergeSortedArrays(new int[][]{{5}}), new int[]{5}));
        check(Arrays.equals(
            Template.mergeSortedArrays(new int[][]{
                {1, 4, 4, Integer.MAX_VALUE}, {}, {Integer.MIN_VALUE, -2, 4}, {0}}),
            new int[]{Integer.MIN_VALUE, -2, 0, 1, 4, 4, 4, Integer.MAX_VALUE}));
    }

    private static void testMatrixAndWindow() {
        int[][] matrix = {{-5, 1, 9}, {1, 11, 13}, {12, 13, 15}};
        int[] sorted = {-5, 1, 1, 9, 11, 12, 13, 13, 15};
        for (int k = 1; k <= sorted.length; k++) {
            check(Template.kthSmallestInMatrix(matrix, k) == sorted[k - 1]);
        }
        check(Template.kthSmallestInMatrix(matrix, 10) == -1);
        check(Template.kthSmallestInMatrix(new int[][]{{3}}, 1) == 3);

        check(Template.slidingWindowMaximum(null, 3).length == 0);
        check(Template.slidingWindowMaximum(new int[]{1}, 0).length == 0);
        int[] nums = {1, 3, -1, -3, 5, 3, 3, 7};
        check(Arrays.equals(Template.slidingWindowMaximum(nums, 1), nums));
        check(Arrays.equals(Template.slidingWindowMaximum(nums, 3), new int[]{3, 3, 5, 5, 5, 7}));
        check(Arrays.equals(Template.slidingWindowMaximum(nums, nums.length), new int[]{7}));
    }
}
