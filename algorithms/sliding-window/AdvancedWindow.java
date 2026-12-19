import java.util.*;

/**
 * Advanced Sliding Window templates.
 * SlidingMedianWindow: dual-heap with lazy deletion, O(log K) add/remove,
 *   O(1) lower median and minimum L1 cost.
 * slidingWindowMex: smallest non-negative integer missing from each window.
 */
public class AdvancedWindow {

    static class SlidingMedianWindow {
        private final PriorityQueue<Integer> low = new PriorityQueue<>(Collections.reverseOrder());
        private final PriorityQueue<Integer> high = new PriorityQueue<>();
        private final Map<Integer, Integer> delayed = new HashMap<>();
        private int lowSize = 0, highSize = 0;
        private long lowSum = 0, highSum = 0;

        private void pruneLow() {
            while (!low.isEmpty() && delayed.getOrDefault(low.peek(), 0) > 0) {
                int v = low.poll();
                if (delayed.merge(v, -1, Integer::sum) == 0) delayed.remove(v);
            }
        }

        private void pruneHigh() {
            while (!high.isEmpty() && delayed.getOrDefault(high.peek(), 0) > 0) {
                int v = high.poll();
                if (delayed.merge(v, -1, Integer::sum) == 0) delayed.remove(v);
            }
        }

        private void rebalance() {
            if (lowSize > highSize + 1) {
                pruneLow();
                int v = low.poll();
                lowSize--; lowSum -= v;
                high.offer(v);
                highSize++; highSum += v;
                pruneLow();
            } else if (lowSize < highSize) {
                pruneHigh();
                int v = high.poll();
                highSize--; highSum -= v;
                low.offer(v);
                lowSize++; lowSum += v;
                pruneHigh();
            }
        }

        public void add(int val) {
            pruneLow();
            if (low.isEmpty() || val <= low.peek()) {
                low.offer(val);
                lowSize++; lowSum += val;
            } else {
                high.offer(val);
                highSize++; highSum += val;
            }
            rebalance();
        }

        public void remove(int val) {
            pruneLow();
            boolean inLow = !low.isEmpty() && val <= low.peek();
            delayed.merge(val, 1, Integer::sum);
            if (inLow) {
                lowSize--; lowSum -= val;
                if (val == low.peek()) pruneLow();
            } else {
                highSize--; highSum -= val;
                pruneHigh();
            }
            rebalance();
        }

        public int lowerMedian() {
            pruneLow();
            return low.peek();
        }

        public double medianFloat() {
            pruneLow();
            if (lowSize > highSize) return low.peek();
            pruneHigh();
            return (low.peek() + (double) high.peek()) / 2.0;
        }

        public long minL1Cost() {
            long med = lowerMedian();
            return (med * lowSize - lowSum) + (highSum - med * highSize);
        }
    }

    public static long[][] slidingWindowMedianAndCost(int[] nums, int k) {
        if (k <= 0 || k > nums.length) return new long[][]{new long[0], new long[0]};
        SlidingMedianWindow win = new SlidingMedianWindow();
        long[] medians = new long[nums.length - k + 1];
        long[] costs = new long[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            win.add(nums[i]);
            if (i >= k) win.remove(nums[i - k]);
            if (i >= k - 1) {
                medians[i - k + 1] = win.lowerMedian();
                costs[i - k + 1] = win.minL1Cost();
            }
        }
        return new long[][]{medians, costs};
    }

    public static int[] slidingWindowMex(int[] nums, int k) {
        int n = nums.length;
        if (k <= 0 || k > n) return new int[0];
        int[] freq = new int[k + 1];
        PriorityQueue<Integer> missing = new PriorityQueue<>();
        for (int i = 0; i <= k; i++) missing.offer(i);
        int[] ans = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            if (0 <= x && x <= k) freq[x]++;
            if (i >= k) {
                int old = nums[i - k];
                if (0 <= old && old <= k) {
                    freq[old]--;
                    if (freq[old] == 0) missing.offer(old);
                }
            }
            if (i >= k - 1) {
                while (freq[missing.peek()] > 0) missing.poll();
                ans[i - k + 1] = missing.peek();
            }
        }
        return ans;
    }

    public static void main(String[] args) {
        long[][] res = slidingWindowMedianAndCost(new int[]{2, 4, 3, 5, 8, 1, 2, 1}, 3);
        if (!Arrays.equals(res[0], new long[]{3, 4, 5, 5, 2, 1})) throw new AssertionError("medians wrong");
        if (!Arrays.equals(res[1], new long[]{2, 2, 5, 7, 7, 1})) throw new AssertionError("costs wrong");
        if (!Arrays.equals(slidingWindowMex(new int[]{0, 2, 1, 0, 3}, 3), new int[]{3, 3, 2})) throw new AssertionError("mex wrong");
        System.out.println("Advanced sliding window smoke test passed.");
    }
}