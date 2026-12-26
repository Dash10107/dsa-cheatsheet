import java.io.*;
import java.util.*;

/**
 * FastScanner competitive programming starter.
 *
 * Copy this file as Main.java for a judge, or keep the class name and run
 * StarterFastIO locally. Input format for the demo solve method is a test
 * case count followed by n and then n integers for each case. The output
 * for each case is the sum of its array.
 *
 * Time:  O(total input size) for scanning
 * Space: O(buffer size plus arrays created by solve)
 */
public class StarterFastIO {
    static class FastScanner {
        private static final int BUFFER_SIZE = 1 << 16;
        private final InputStream in;
        private final byte[] buffer = new byte[BUFFER_SIZE];
        private int ptr = 0;
        private int len = 0;

        FastScanner() {
            this(System.in);
        }

        FastScanner(InputStream in) {
            this.in = in;
        }

        private int readByte() {
            if (ptr >= len) {
                try {
                    len = in.read(buffer);
                } catch (IOException e) {
                    throw new UncheckedIOException(e);
                }
                ptr = 0;
                if (len <= 0) return -1;
            }
            return buffer[ptr++];
        }

        boolean hasNext() {
            int c;
            do {
                c = readByte();
                if (c == -1) return false;
            } while (c <= ' ');
            ptr--;
            return true;
        }

        String next() {
            int c;
            do {
                c = readByte();
                if (c == -1) return "";
            } while (c <= ' ');
            StringBuilder sb = new StringBuilder();
            while (c > ' ') {
                sb.append((char) c);
                c = readByte();
            }
            return sb.toString();
        }

        String nextLine() {
            int c = readByte();
            if (c == -1) return "";
            StringBuilder sb = new StringBuilder();
            while (c != -1 && c != '\n') {
                if (c != '\r') sb.append((char) c);
                c = readByte();
            }
            return sb.toString();
        }

        long nextLong() {
            int c;
            do {
                c = readByte();
                if (c == -1) return 0;
            } while (c <= ' ');
            boolean negative = false;
            if (c == '-') {
                negative = true;
                c = readByte();
            }
            long value = 0;
            while (c > ' ') {
                value = value * 10 + (c - '0');
                c = readByte();
            }
            return negative ? -value : value;
        }

        int nextInt() {
            return (int) nextLong();
        }

        double nextDouble() {
            return Double.parseDouble(next());
        }

        int[] nextIntArray(int n) {
            int[] a = new int[n];
            for (int i = 0; i < n; i++) a[i] = nextInt();
            return a;
        }

        long[] nextLongArray(int n) {
            long[] a = new long[n];
            for (int i = 0; i < n; i++) a[i] = nextLong();
            return a;
        }
    }

    static long gcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
    }

    static long lcm(long a, long b) {
        if (a == 0 || b == 0) return 0;
        return Math.abs(a / gcd(a, b) * b);
    }

    static long modPow(long base, long exp, long mod) {
        long result = 1 % mod;
        base %= mod;
        while (exp > 0) {
            if ((exp & 1) == 1) result = result * base % mod;
            base = base * base % mod;
            exp >>= 1;
        }
        return result;
    }

    static boolean[] sieve(int n) {
        boolean[] isPrime = new boolean[n + 1];
        if (n >= 2) Arrays.fill(isPrime, 2, n + 1, true);
        for (int p = 2; (long) p * p <= n; p++) {
            if (isPrime[p]) {
                for (int x = p * p; x <= n; x += p) isPrime[x] = false;
            }
        }
        return isPrime;
    }

    static void solve(FastScanner fs, PrintWriter out) {
        if (!fs.hasNext()) return;
        int t = fs.nextInt();
        while (t-- > 0) {
            int n = fs.nextInt();
            long[] a = fs.nextLongArray(n);
            long sum = 0;
            for (long value : a) sum += value;
            out.println(sum);
        }
    }

    public static void main(String[] args) {
        FastScanner fs = new FastScanner();
        PrintWriter out = new PrintWriter(new BufferedWriter(
            new OutputStreamWriter(System.out)));
        solve(fs, out);
        out.flush();
    }
}
