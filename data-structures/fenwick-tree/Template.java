import java.util.*;

/**
 * Fenwick Tree (Binary Indexed Tree) templates.
 *
 * All public indices are 0 based and range bounds are inclusive.
 * Fenwick supports point add and prefix sum. RangeFenwick supports
 * range add and range sum. XorFenwick supports point xor update and
 * prefix xor query.
 *
 * Time:  O(log n) per update or query, O(n) build from an array
 * Space: O(n)
 */
public class Template {
    static class Fenwick {
        private final int n;
        private final long[] bit;

        Fenwick(int n) {
            if (n < 0) throw new IllegalArgumentException("n must not be negative");
            this.n = n;
            bit = new long[n + 1];
        }

        Fenwick(long[] a) {
            this(a.length);
            for (int i = 0; i < n; i++) bit[i + 1] = a[i];
            for (int i = 1; i <= n; i++) {
                int j = i + (i & -i);
                if (j <= n) bit[j] += bit[i];
            }
        }

        void add(int idx, long delta) {
            check(idx);
            for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
        }

        long prefixSum(int idx) {
            if (idx < 0) return 0;
            check(idx);
            long sum = 0;
            for (int i = idx + 1; i > 0; i -= i & -i) sum += bit[i];
            return sum;
        }

        long rangeSum(int l, int r) {
            if (l > r) throw new IllegalArgumentException("empty range");
            check(l);
            check(r);
            return prefixSum(r) - prefixSum(l - 1);
        }

        int lowerBound(long target) {
            if (target <= 0) return 0;
            int idx = 0;
            for (int d = Integer.highestOneBit(Math.max(1, n)); d > 0; d >>= 1) {
                int next = idx + d;
                if (next <= n && bit[next] < target) {
                    idx = next;
                    target -= bit[next];
                }
            }
            return idx;
        }

        private void check(int idx) {
            if (idx < 0 || idx >= n) throw new IndexOutOfBoundsException("index " + idx);
        }
    }

    static class RangeFenwick {
        private final int n;
        private final Fenwick b1;
        private final Fenwick b2;

        RangeFenwick(int n) {
            this.n = n;
            b1 = new Fenwick(n + 2);
            b2 = new Fenwick(n + 2);
        }

        RangeFenwick(long[] a) {
            this(a.length);
            for (int i = 0; i < a.length; i++) rangeAdd(i, i, a[i]);
        }

        void rangeAdd(int l, int r, long value) {
            if (l < 0 || r < l || r >= n) throw new IndexOutOfBoundsException("range");
            b1.add(l, value);
            b1.add(r + 1, -value);
            b2.add(l, value * (l - 1L));
            b2.add(r + 1, -value * r);
        }

        private long prefix(int idx) {
            if (idx < 0) return 0;
            return b1.prefixSum(idx) * idx - b2.prefixSum(idx);
        }

        long rangeSum(int l, int r) {
            if (l < 0 || r < l || r >= n) throw new IndexOutOfBoundsException("range");
            return prefix(r) - prefix(l - 1);
        }
    }

    static class XorFenwick {
        private final int n;
        private final long[] bit;

        XorFenwick(int n) {
            if (n < 0) throw new IllegalArgumentException("n must not be negative");
            this.n = n;
            bit = new long[n + 1];
        }

        XorFenwick(long[] a) {
            this(a.length);
            for (int i = 0; i < n; i++) bit[i + 1] = a[i];
            for (int i = 1; i <= n; i++) {
                int j = i + (i & -i);
                if (j <= n) bit[j] ^= bit[i];
            }
        }

        void xorUpdate(int idx, long value) {
            check(idx);
            for (int i = idx + 1; i <= n; i += i & -i) bit[i] ^= value;
        }

        long prefixXor(int idx) {
            if (idx < 0) return 0;
            check(idx);
            long ans = 0;
            for (int i = idx + 1; i > 0; i -= i & -i) ans ^= bit[i];
            return ans;
        }

        long rangeXor(int l, int r) {
            if (l > r) throw new IllegalArgumentException("empty range");
            check(l);
            check(r);
            return prefixXor(r) ^ prefixXor(l - 1);
        }

        private void check(int idx) {
            if (idx < 0 || idx >= n) throw new IndexOutOfBoundsException("index " + idx);
        }
    }

    private static void check(long actual, long expected, String label) {
        if (actual != expected) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    public static void main(String[] args) {
        Fenwick fw = new Fenwick(new long[]{1, 2, 3, 4, 5});
        check(fw.prefixSum(2), 6, "prefix");
        check(fw.rangeSum(1, 3), 9, "range");
        fw.add(2, 10);
        check(fw.rangeSum(0, 4), 25, "after add");
        check(fw.lowerBound(6), 2, "lower bound");
        RangeFenwick rf = new RangeFenwick(new long[]{1, 2, 3, 4});
        rf.rangeAdd(1, 2, 5);
        check(rf.rangeSum(0, 3), 20, "range add sum");
        check(rf.rangeSum(1, 2), 15, "range add middle");
        XorFenwick xf = new XorFenwick(new long[]{1, 2, 3, 4});
        check(xf.prefixXor(3), 4, "prefix xor");
        check(xf.rangeXor(1, 2), 1, "range xor");
        xf.xorUpdate(0, 1);
        check(xf.prefixXor(0), 0, "xor update");
        System.out.println("All Fenwick tests passed.");
    }
}
