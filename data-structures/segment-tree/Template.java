import java.util.*;
import java.util.function.BinaryOperator;

/**
 * Segment Tree templates.
 *
 * SegTree is an iterative monoid tree. Its operation must be associative
 * and the identity must satisfy op(identity, x) = op(x, identity) = x.
 * LazySegTree supports range add with range sum, minimum, and maximum.
 *
 * Indices are 0 based. Bounds are inclusive unless a method name says
 * Excl, which means the right bound is exclusive.
 *
 * Time:  O(n) build, O(log n) update and query
 * Space: O(n)
 */
public class Template {
    static class SegTree<T> {
        private final int n;
        private final int size;
        private final T identity;
        private final BinaryOperator<T> op;
        private final Object[] tree;

        SegTree(T[] a, T identity, BinaryOperator<T> op) {
            n = a.length;
            int s = 1;
            while (s < n) s <<= 1;
            size = s;
            this.identity = identity;
            this.op = op;
            tree = new Object[2 * size];
            Arrays.fill(tree, identity);
            System.arraycopy(a, 0, tree, size, n);
            for (int i = size - 1; i > 0; i--) pull(i);
        }

        @SuppressWarnings("unchecked")
        private T value(int i) {
            return (T) tree[i];
        }

        private void pull(int i) {
            tree[i] = op.apply(value(i << 1), value(i << 1 | 1));
        }

        void set(int pos, T value) {
            check(pos);
            int i = pos + size;
            tree[i] = value;
            for (i >>= 1; i > 0; i >>= 1) pull(i);
        }

        T get(int pos) {
            check(pos);
            return value(pos + size);
        }

        T prod(int l, int r) {
            if (l > r) throw new IllegalArgumentException("empty range");
            check(l);
            check(r);
            return prodExcl(l, r + 1);
        }

        T prodExcl(int l, int r) {
            if (l < 0 || r < l || r > n) throw new IndexOutOfBoundsException("range");
            T left = identity;
            T right = identity;
            int a = l + size;
            int b = r + size;
            while (a < b) {
                if ((a & 1) == 1) left = op.apply(left, value(a++));
                if ((b & 1) == 1) right = op.apply(value(--b), right);
                a >>= 1;
                b >>= 1;
            }
            return op.apply(left, right);
        }

        T allProd() {
            return value(1);
        }

        private void check(int pos) {
            if (pos < 0 || pos >= n) throw new IndexOutOfBoundsException("index " + pos);
        }
    }

    static class LazySegTree {
        private final int n;
        private final long[] sum;
        private final long[] mn;
        private final long[] mx;
        private final long[] lazy;

        LazySegTree(long[] a) {
            n = a.length;
            sum = new long[Math.max(4, 4 * n)];
            mn = new long[Math.max(4, 4 * n)];
            mx = new long[Math.max(4, 4 * n)];
            lazy = new long[Math.max(4, 4 * n)];
            if (n > 0) build(1, 0, n - 1, a);
        }

        private void build(int node, int l, int r, long[] a) {
            if (l == r) {
                sum[node] = mn[node] = mx[node] = a[l];
                return;
            }
            int mid = (l + r) >>> 1;
            build(node << 1, l, mid, a);
            build(node << 1 | 1, mid + 1, r, a);
            pull(node);
        }

        private void apply(int node, int l, int r, long value) {
            sum[node] += value * (r - l + 1L);
            mn[node] += value;
            mx[node] += value;
            lazy[node] += value;
        }

        private void push(int node, int l, int r) {
            if (lazy[node] != 0 && l != r) {
                int mid = (l + r) >>> 1;
                apply(node << 1, l, mid, lazy[node]);
                apply(node << 1 | 1, mid + 1, r, lazy[node]);
            }
            lazy[node] = 0;
        }

        private void pull(int node) {
            sum[node] = sum[node << 1] + sum[node << 1 | 1];
            mn[node] = Math.min(mn[node << 1], mn[node << 1 | 1]);
            mx[node] = Math.max(mx[node << 1], mx[node << 1 | 1]);
        }

        void rangeAdd(int l, int r, long value) {
            checkRange(l, r);
            rangeAdd(1, 0, n - 1, l, r, value);
        }

        private void rangeAdd(int node, int l, int r, int ql, int qr, long value) {
            if (qr < l || r < ql) return;
            if (ql <= l && r <= qr) {
                apply(node, l, r, value);
                return;
            }
            push(node, l, r);
            int mid = (l + r) >>> 1;
            rangeAdd(node << 1, l, mid, ql, qr, value);
            rangeAdd(node << 1 | 1, mid + 1, r, ql, qr, value);
            pull(node);
        }

        long rangeSum(int l, int r) {
            checkRange(l, r);
            return query(1, 0, n - 1, l, r)[0];
        }

        long rangeMin(int l, int r) {
            checkRange(l, r);
            return query(1, 0, n - 1, l, r)[1];
        }

        long rangeMax(int l, int r) {
            checkRange(l, r);
            return query(1, 0, n - 1, l, r)[2];
        }

        long pointQuery(int pos) {
            return rangeSum(pos, pos);
        }

        void set(int pos, long value) {
            rangeAdd(pos, pos, value - pointQuery(pos));
        }

        private long[] query(int node, int l, int r, int ql, int qr) {
            if (qr < l || r < ql) {
                return new long[]{0, Long.MAX_VALUE, Long.MIN_VALUE};
            }
            if (ql <= l && r <= qr) {
                return new long[]{sum[node], mn[node], mx[node]};
            }
            push(node, l, r);
            int mid = (l + r) >>> 1;
            long[] left = query(node << 1, l, mid, ql, qr);
            long[] right = query(node << 1 | 1, mid + 1, r, ql, qr);
            pull(node);
            return new long[]{
                left[0] + right[0],
                Math.min(left[1], right[1]),
                Math.max(left[2], right[2])
            };
        }

        private void checkRange(int l, int r) {
            if (l < 0 || r < l || r >= n) throw new IndexOutOfBoundsException("range");
        }
    }

    private static void check(long actual, long expected, String label) {
        if (actual != expected) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    public static void main(String[] args) {
        SegTree<Long> st = new SegTree<>(
            new Long[]{1L, 2L, 3L, 4L, 5L}, 0L, Long::sum);
        check(st.prod(1, 3), 9, "sum range");
        check(st.prodExcl(0, 5), 15, "sum exclusive");
        st.set(2, 10L);
        check(st.allProd(), 22, "sum after set");
        SegTree<Long> mn = new SegTree<>(
            new Long[]{4L, 2L, 7L}, Long.MAX_VALUE, Math::min);
        check(mn.prod(0, 2), 2, "min range");

        LazySegTree lazy = new LazySegTree(new long[]{1, 2, 3, 4});
        lazy.rangeAdd(1, 2, 5);
        check(lazy.rangeSum(0, 3), 20, "lazy sum");
        check(lazy.rangeMin(0, 3), 1, "lazy min");
        check(lazy.rangeMax(0, 3), 8, "lazy max");
        lazy.set(0, 10);
        check(lazy.pointQuery(0), 10, "lazy set");
        check(lazy.rangeSum(0, 3), 29, "lazy sum after set");
        System.out.println("All Segment Tree tests passed.");
    }
}
