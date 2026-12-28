import java.util.Arrays;
import java.util.Random;

public class PrefixSumTest {

    private static void check(boolean value, String message) {
        if (!value) throw new AssertionError(message);
    }

    private static void expectException(Runnable action) {
        try {
            action.run();
        } catch (IllegalArgumentException expected) {
            return;
        }
        throw new AssertionError("Expected IllegalArgumentException");
    }

    private static void testPrefixSum1D() {
        int[] nums = {2, 4, 6, 8};
        int[] prefix = Template.PrefixSum.buildPrefixSum(nums);

        check(Arrays.equals(prefix, new int[]{0, 2, 6, 12, 20}),
                "Normal prefix sum");

        check(Template.PrefixSum.rangeSum(prefix, 1, 3) == 18,
                "Partial range sum");

        check(Template.PrefixSum.rangeSum(prefix, 0, 3) == 20,
                "Full range sum");

        check(Template.PrefixSum.rangeSum(prefix, 2, 2) == 6,
                "Single element range");

        check(Arrays.equals(
                Template.PrefixSum.buildPrefixSum(new int[]{}),
                new int[]{0}), "Empty array");

        check(Arrays.equals(
                Template.PrefixSum.buildPrefixSum(new int[]{5}),
                new int[]{0, 5}), "Single element");

        check(Arrays.equals(
                Template.PrefixSum.buildPrefixSum(new int[]{-2, 3, -4}),
                new int[]{0, -2, 1, -3}), "Negative values");

        check(Arrays.equals(
                Template.PrefixSum.buildPrefixSum(new int[]{2, 2, 2}),
                new int[]{0, 2, 4, 6}), "Duplicate values");

        check(Arrays.equals(
                Template.PrefixSum.buildPrefixSum(
                        new int[]{Integer.MAX_VALUE, Integer.MIN_VALUE}),
                new int[]{0, Integer.MAX_VALUE, -1}), "Boundary values");
    }

    private static void testPrefixSum2D() {
        int[][] matrix = {
            {1, 2, 3},
            {4, -5, 6}
        };

        int[][] prefix = Template.PrefixSum.build2DPrefixSum(matrix);

        int[][] expected = {
            {0, 0, 0, 0},
            {0, 1, 3, 6},
            {0, 5, 2, 11}
        };

        check(Arrays.deepEquals(prefix, expected), "2D prefix table");

        check(Template.PrefixSum.rangeSum2D(prefix, 0, 0, 1, 2) == 11,
                "Full matrix sum");

        check(Template.PrefixSum.rangeSum2D(prefix, 0, 1, 1, 2) == 6,
                "Partial matrix sum");

        check(Template.PrefixSum.rangeSum2D(prefix, 1, 1, 1, 1) == -5,
                "Single cell query");

        Template.PrefixSum.NumMatrix obj =
                new Template.PrefixSum.NumMatrix(matrix);

        check(obj.sumRegion(0, 1, 1, 2) == 6, "NumMatrix query");

        for (int rows : new int[]{0, 1, 2}) {
            int[][] empty = new int[rows][0];

            int[][] emptyPrefix =
                    Template.PrefixSum.build2DPrefixSum(empty);

            check(emptyPrefix.length == 0, "Empty matrix");

            expectException(() ->
                Template.PrefixSum.rangeSum2D(emptyPrefix, 0, 0, 0, 0)
            );

            Template.PrefixSum.NumMatrix emptyMatrix =
                    new Template.PrefixSum.NumMatrix(empty);

            expectException(() ->
                emptyMatrix.sumRegion(0, 0, 0, 0)
            );
        }
    }

    private static void testSubarraySum() {
        check(Template.PrefixSum.subarraySum(new int[]{1, 1, 1}, 2)
                == 2, "Duplicate values");

        check(Template.PrefixSum.subarraySum(new int[]{1, -1, 0}, 0)
                == 3, "Mixed signs and zero");

        check(Template.PrefixSum.subarraySum(new int[]{}, 0)
                == 0, "Empty input");

        check(Template.PrefixSum.subarraySum(new int[]{5}, 5)
                == 1, "Single element");

        check(Template.subarraySum(new int[]{1, 1, 1}, 2)
                == 2, "Standalone subarray sum");
    }

    private static void testDivisibleSubarrays() {
        int[] nums = {4, 5, 0, -2, -3, 1};

        check(Template.PrefixSum.subarraysDivByK(nums, 5)
                == 7, "Positive divisor");

        check(Template.PrefixSum.subarraysDivByK(nums, -5)
                == 7, "Negative divisor");

        check(Template.PrefixSum.subarraysDivByK(new int[]{}, 5)
                == 0, "Empty input");

        expectException(() ->
            Template.PrefixSum.subarraysDivByK(nums, 0)
        );

        expectException(() ->
            Template.PrefixSum.subarraysDivByK(new int[]{}, 0)
        );

        check(Template.PrefixSum.subarraysDivByK(
                new int[]{2000000000, 2000000000}, 3)
                == 0, "Prefix sum overflow");

        check(Template.PrefixSum.subarraysDivByK(
                new int[]{2}, Integer.MAX_VALUE)
                == 0, "Remainder overflow");
    }

    private static void testLargeCounts() {
        int[] nums = new int[100000];
        long expected = 100000L * 100001L / 2;

        check(Template.PrefixSum.subarraySum(nums, 0)
                == expected, "64-bit subarray count");

        check(Template.PrefixSum.subarraysDivByK(nums, 1)
                == expected, "64-bit divisible count");

        check(Template.PrefixSum.numberOfSubarrays(nums, 0)
                == expected, "64-bit nice subarray count");

        check(Template.subarraySum(nums, 0)
                == expected, "64-bit standalone count");
    }

    private static void testOtherAlgorithms() {
        check(Template.PrefixSum.checkSubarraySum(
                new int[]{23, 2, 4, 6, 7}, 6),
                "Continuous subarray");

        check(!Template.PrefixSum.checkSubarraySum(
                new int[]{5}, 5), "Minimum subarray length");

        check(Template.PrefixSum.checkSubarraySum(
                new int[]{0, 0}, 0), "Zero divisor continuous sum");

        check(Template.PrefixSum.numberOfSubarrays(
                new int[]{1, 1, 2, 1, 1}, 3)
                == 2, "Nice subarrays");

        check(Arrays.equals(
                Template.PrefixSum.subarraySumIndices(
                    new int[]{2, 4, 6, 8}, 10),
                new int[]{1, 2}), "Subarray indices");

        check(Template.PrefixSum.maxSubArrayLen(
                new int[]{1, -1, 5, -2, 3}, 3)
                == 4, "Maximum subarray length");

        check(Template.findMaxLength(new int[]{0, 1, 0})
                == 2, "Contiguous array");
    }

    private static void testRandomizedRanges() {
        Random random = new Random(42);

        for (int t = 0; t < 200; t++) {
            int[] nums = new int[random.nextInt(15) + 1];

            for (int i = 0; i < nums.length; i++) {
                nums[i] = random.nextInt(41) - 20;
            }

            int[] prefix = Template.PrefixSum.buildPrefixSum(nums);

            for (int l = 0; l < nums.length; l++) {
                int expected = 0;

                for (int r = l; r < nums.length; r++) {
                    expected += nums[r];

                    check(Template.PrefixSum.rangeSum(prefix, l, r)
                            == expected, "Randomized range sum");
                }
            }
        }
    }

    private static void testProductExceptSelf() {
        check(Arrays.equals(
                Template.PrefixSum.productExceptSelf(new int[]{}),
                new int[]{}), "Empty product");

        check(Arrays.equals(
                Template.PrefixSum.productExceptSelf(new int[]{1, 2, 3, 4}),
                new int[]{24, 12, 8, 6}), "Product except self");

        check(Arrays.equals(
                Template.PrefixSum.productExceptSelf(new int[]{5}),
                new int[]{1}), "Single element product");

        check(Arrays.equals(
                Template.PrefixSum.productExceptSelf(
                    new int[]{-1, 1, 0, -3, 3}),
                new int[]{0, 0, 9, 0, 0}), "Product with zero");
    }

    public static void main(String[] args) {
        testPrefixSum1D();
        testPrefixSum2D();
        testSubarraySum();
        testDivisibleSubarrays();
        testLargeCounts();
        testOtherAlgorithms();
        testRandomizedRanges();
        testProductExceptSelf();

        System.out.println("All prefix sum tests passed.");
    }
}