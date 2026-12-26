import java.util.*;

/**
 * Sparse Table: O(1) idempotent range queries after O(n log n) preprocessing.
 *
 * Queries below use inclusive bounds [l, r]. Exclusive right bound helpers
 * accept [l, r) and convert it to the inclusive form.
 *
 * This only works for idempotent operations such as min, max, and gcd,
 * because the two overlapping blocks may count elements twice.
 *
 * Time:  O(n log n) build, O(1) query
 * Space: O(n log n)
 */
public class Template {
    static class SparseTable {
        private final int n;
        private final int[] lg;
        private final long[][] mn;
        private final long[][] mx;
        private final long[][] gc;

        SparseTable(long[] a) {
            if (a == null || a.length == 0) {
                throw new IllegalArgumentException("array must not be empty");
            }
            n = a.length;
            lg = new int[n + 1];
            for (int i = 2; i <= n; i++) {
                lg[i] = lg[i / 2] + 1;
            }
            int k = lg[n] + 1;
            mn = new long[k][n];
            mx = new long[k][n];
            gc = new long[k][n];
            for (int i = 0; i < n; i++) {
                mn[0][i] = a[i];
                mx[0][i] = a[i];
                gc[0][i] = Math.abs(a[i]);
            }
            for (int j = 1; j < k; j++) {
                int len = 1 << j;
                int half = len >> 1;
                for (int i = 0; i + len <= n; i++) {
                    mn[j][i] = Math.min(mn[j - 1][i], mn[j - 1][i + half]);
                    mx[j][i] = Math.max(mx[j - 1][i], mx[j - 1][i + half]);
                    gc[j][i] = gcd(gc[j - 1][i], gc[j - 1][i + half]);
                }
            }
        }

        private void checkInclusive(int l, int r) {
            if (l < 0 || r < l || r >= n) {
                throw new IndexOutOfBoundsException("invalid range [" + l + ", " + r + "]");
            }
        }

        private void checkExclusive(int l, int r) {
            if (l < 0 || r <= l || r > n) {
                throw new IndexOutOfBoundsException("invalid range [" + l + ", " + r + ")");
            }
        }

        long queryMin(int l, int r) {
            checkInclusive(l, r);
            int j = lg[r - l + 1];
            return Math.min(mn[j][l], mn[j][r - (1 << j) + 1]);
        }

        long queryMax(int l, int r) {
            checkInclusive(l, r);
            int j = lg[r - l + 1];
            return Math.max(mx[j][l], mx[j][r - (1 << j) + 1]);
        }

        long queryGcd(int l, int r) {
            checkInclusive(l, r);
            int j = lg[r - l + 1];
            return gcd(gc[j][l], gc[j][r - (1 << j) + 1]);
        }

        long queryMinExcl(int l, int r) {
            checkExclusive(l, r);
            return queryMin(l, r - 1);
        }

        long queryMaxExcl(int l, int r) {
            checkExclusive(l, r);
            return queryMax(l, r - 1);
        }

        long queryGcdExcl(int l, int r) {
            checkExclusive(l, r);
            return queryGcd(l, r - 1);
        }

        private static long gcd(long a, long b) {
            a = Math.abs(a);
            b = Math.abs(b);
            while (b != 0) {
                long t = a % b;
                a = b;
                b = t;
            }
            return a;
        }
    }

    private static void check(long actual, long expected, String label) {
        if (actual != expected) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    public static void main(String[] args) {
        SparseTable st = new SparseTable(new long[]{4, 6, 1, 8, 3, 7, 2});
        check(st.queryMin(0, 6), 1, "min all");
        check(st.queryMax(0, 6), 8, "max all");
        check(st.queryGcd(0, 1), 2, "gcd first pair");
        check(st.queryMin(2, 2), 1, "single element");
        check(st.queryMaxExcl(3, 6), 8, "exclusive max");
        check(st.queryMinExcl(4, 7), 2, "exclusive min");
        check(st.queryGcdExcl(0, 2), 2, "exclusive gcd");
        System.out.println("All Sparse Table tests passed.");
    }
}
