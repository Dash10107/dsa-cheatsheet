import java.util.Arrays;

/**
 * Difference arrays: O(1) range-add updates, O(n) / O(n*m) final build.
 *
 * Use when many range increments are applied offline and only the final
 * array (or matrix) is needed. All indices are 0-based and inclusive.
 * Values are {@code long} so repeated updates do not overflow {@code int}.
 */
public class DifferenceArray {

    /** 1D difference array for range-add updates on a fixed-size array. */
    static class Difference1D {
        private final long[] diff;
        private final int n;

        Difference1D(int n) {
            if (n < 0 || n == Integer.MAX_VALUE) {
                // MAX_VALUE would overflow the n + 1 sentinel allocation.
                throw new IllegalArgumentException(
                        "size must be non-negative and less than Integer.MAX_VALUE");
            }
            this.n = n;
            this.diff = new long[n + 1];
        }

        /** Adds {@code value} to every index in {@code [left, right]}. O(1). */
        void add(int left, int right, long value) {
            if (left < 0 || right >= n || left > right) {
                throw new IndexOutOfBoundsException(
                        "range [" + left + ", " + right + "] out of bounds for size " + n);
            }
            diff[left] += value;
            diff[right + 1] -= value;
        }

        /** Materialises the final array after all updates. O(n). */
        long[] build() {
            long[] result = new long[n];
            long running = 0;
            for (int i = 0; i < n; i++) {
                running += diff[i];
                result[i] = running;
            }
            return result;
        }
    }

    /** 2D difference array for rectangle-add updates on a fixed-size matrix. */
    static class Difference2D {
        private final long[][] diff;
        private final int rows;
        private final int cols;

        Difference2D(int rows, int cols) {
            if (rows < 0 || cols < 0
                    || rows == Integer.MAX_VALUE || cols == Integer.MAX_VALUE) {
                // MAX_VALUE would overflow the +1 sentinel allocation.
                throw new IllegalArgumentException(
                        "dimensions must be non-negative and less than Integer.MAX_VALUE");
            }
            this.rows = rows;
            this.cols = cols;
            this.diff = new long[rows + 1][cols + 1];
        }

        /**
         * Adds {@code value} to every cell in the rectangle from
         * {@code (row1, col1)} to {@code (row2, col2)} inclusive. O(1).
         */
        void add(int row1, int col1, int row2, int col2, long value) {
            if (row1 < 0 || col1 < 0 || row2 >= rows || col2 >= cols
                    || row1 > row2 || col1 > col2) {
                throw new IndexOutOfBoundsException(
                        "rectangle (" + row1 + ", " + col1 + ")-(" + row2 + ", " + col2
                                + ") out of bounds for " + rows + "x" + cols);
            }
            diff[row1][col1] += value;
            diff[row2 + 1][col1] -= value;
            diff[row1][col2 + 1] -= value;
            diff[row2 + 1][col2 + 1] += value;
        }

        /** Materialises the final matrix after all updates. O(rows * cols). */
        long[][] build() {
            long[][] result = new long[rows][cols];
            for (int i = 0; i < rows; i++) {
                for (int j = 0; j < cols; j++) {
                    long up = i > 0 ? result[i - 1][j] : 0;
                    long left = j > 0 ? result[i][j - 1] : 0;
                    long upLeft = (i > 0 && j > 0) ? result[i - 1][j - 1] : 0;
                    result[i][j] = diff[i][j] + up + left - upLeft;
                }
            }
            return result;
        }
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    public static void main(String[] args) {
        // 1D: overlapping range updates
        Difference1D oneD = new Difference1D(5);
        oneD.add(0, 2, 10);
        oneD.add(1, 4, 5);
        oneD.add(4, 4, -3);
        check(Arrays.equals(oneD.build(), new long[] {10, 15, 15, 5, 2}),
                "1D overlapping updates");

        // 1D: full-range and single-element updates, long overflow headroom
        Difference1D big = new Difference1D(3);
        big.add(0, 2, 2_000_000_000L);
        big.add(1, 1, 2_000_000_000L);
        check(Arrays.equals(big.build(),
                new long[] {2_000_000_000L, 4_000_000_000L, 2_000_000_000L}),
                "1D values beyond int range");

        // 1D: empty array builds to empty
        check(new Difference1D(0).build().length == 0, "1D empty build");

        // 1D: invalid ranges are rejected by the explicit guard (checked
        // via its message, so an array-access failure cannot pass instead)
        for (int[] range : new int[][] {{-1, 0}, {0, 5}, {3, 2}}) {
            try {
                new Difference1D(5).add(range[0], range[1], 1);
                throw new AssertionError("expected IndexOutOfBoundsException for 1D range");
            } catch (IndexOutOfBoundsException expected) {
                check(expected.getMessage() != null
                        && expected.getMessage().contains("out of bounds for size 5"),
                        "1D guard message for range " + Arrays.toString(range));
            }
        }

        // Constructors: negative and Integer.MAX_VALUE sizes are rejected
        for (int size : new int[] {-1, Integer.MAX_VALUE}) {
            try {
                new Difference1D(size);
                throw new AssertionError("expected IllegalArgumentException for 1D size");
            } catch (IllegalArgumentException expected) {
                // Unsupported sizes must fail clearly, not wrap the allocation.
            }
            try {
                new Difference2D(size, 2);
                throw new AssertionError("expected IllegalArgumentException for 2D rows");
            } catch (IllegalArgumentException expected) {
                // Same guard on the row dimension.
            }
            try {
                new Difference2D(2, size);
                throw new AssertionError("expected IllegalArgumentException for 2D cols");
            } catch (IllegalArgumentException expected) {
                // Same guard on the column dimension.
            }
        }

        // 2D: overlapping rectangle updates
        Difference2D twoD = new Difference2D(3, 4);
        twoD.add(0, 0, 1, 2, 5);
        twoD.add(1, 1, 2, 3, 7);
        long[][] expected = {
            {5, 5, 5, 0},
            {5, 12, 12, 7},
            {0, 7, 7, 7},
        };
        check(Arrays.deepEquals(twoD.build(), expected), "2D overlapping updates");

        // 2D: single cell and full-matrix updates
        Difference2D cell = new Difference2D(2, 2);
        cell.add(0, 0, 1, 1, 3);
        cell.add(1, 1, 1, 1, 4);
        check(Arrays.deepEquals(cell.build(), new long[][] {{3, 3}, {3, 7}}),
                "2D full-matrix plus single cell");

        // 2D: empty matrices build to empty
        check(new Difference2D(0, 3).build().length == 0, "2D zero rows build");
        check(new Difference2D(3, 0).build()[0].length == 0, "2D zero cols build");

        // 2D: invalid rectangles are rejected by the explicit guard,
        // including row1 > row2 and col1 > col2 (message checked so an
        // array-access failure cannot pass instead)
        for (int[] rect : new int[][] {
                {-1, 0, 0, 0}, {0, -1, 0, 0}, {0, 0, 3, 1}, {0, 0, 1, 4},
                {2, 0, 0, 0}, {0, 2, 0, 0}}) {
            try {
                new Difference2D(3, 4).add(rect[0], rect[1], rect[2], rect[3], 1);
                throw new AssertionError(
                        "expected IndexOutOfBoundsException for 2D rectangle");
            } catch (IndexOutOfBoundsException expected) {
                check(expected.getMessage() != null
                        && expected.getMessage().contains("out of bounds for 3x4"),
                        "2D guard message for rectangle " + Arrays.toString(rect));
            }
        }

        System.out.println("DifferenceArray: all checks passed");
    }
}
