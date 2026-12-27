import java.util.ArrayList;
import java.util.List;

/**
 * Bit manipulation utilities for DSA and competitive programming.
 *
 * Java port of {@code utils/bit_utils.py}, extended with submask
 * iteration and Gosper's hack. All helpers work on {@code long}.
 *
 * Negative inputs use fixed-width 64-bit two's-complement semantics,
 * unlike the Python module's magnitude-based results: for example
 * {@code countSetBits(-12)} is 61 here (2 in Python),
 * {@code highestSetBit(-12)} is {@code Long.MIN_VALUE} (8 in Python),
 * and {@code bitLength(-12)} is 64 (4 in Python).
 */
public class BitUtils {

    /**
     * Counts set bits (1s) in the 64-bit two's-complement form of
     * {@code n}, so negative values count their sign-extension bits
     * (e.g. {@code countSetBits(-12) == 61}).
     */
    public static int countSetBits(long n) {
        return Long.bitCount(n);
    }

    /** True if {@code n} is a power of two ({@code n > 0}, one bit set). */
    public static boolean isPowerOfTwo(long n) {
        return n > 0 && (n & (n - 1)) == 0;
    }

    /** Returns the {@code i}-th bit of {@code n} (0-indexed from right). */
    public static int getBit(long n, int i) {
        checkIndex(i);
        return (int) ((n >>> i) & 1L);
    }

    /** Returns {@code n} with the {@code i}-th bit set to 1. */
    public static long setBit(long n, int i) {
        checkIndex(i);
        return n | (1L << i);
    }

    /** Returns {@code n} with the {@code i}-th bit set to 0. */
    public static long unsetBit(long n, int i) {
        checkIndex(i);
        return n & ~(1L << i);
    }

    /** Returns {@code n} with the {@code i}-th bit flipped. */
    public static long toggleBit(long n, int i) {
        checkIndex(i);
        return n ^ (1L << i);
    }

    /** Value of the lowest set bit (e.g. 12 -&gt; 4), or 0 if {@code n == 0}. */
    public static long lowestSetBit(long n) {
        return n & -n;
    }

    /** Index of the lowest set bit, or -1 if {@code n == 0}. */
    public static int lowestSetBitIndex(long n) {
        return n == 0 ? -1 : Long.numberOfTrailingZeros(n);
    }

    /**
     * Value of the highest set bit (e.g. 12 -&gt; 8), or 0 if
     * {@code n == 0}. For negative {@code n} the sign bit is highest,
     * so the result is {@code Long.MIN_VALUE}.
     */
    public static long highestSetBit(long n) {
        return n == 0 ? 0 : Long.highestOneBit(n);
    }

    /**
     * Number of bits needed to represent {@code n} in binary.
     * Negative values need all 64 bits, so the result is 64.
     */
    public static int bitLength(long n) {
        return n == 0 ? 0 : 64 - Long.numberOfLeadingZeros(n);
    }

    /**
     * All submasks of {@code mask}, in decreasing unsigned order,
     * including {@code mask} itself and 0. Unsigned ordering matters
     * for negative masks: {@code submasks(Long.MIN_VALUE)} is
     * {@code [Long.MIN_VALUE, 0]}, which is decreasing only when the
     * values are read as unsigned. Runs in O(2^popcount(mask)).
     */
    public static List<Long> submasks(long mask) {
        List<Long> result = new ArrayList<>();
        for (long sub = mask; ; sub = (sub - 1) & mask) {
            result.add(sub);
            if (sub == 0) {
                break;
            }
        }
        return result;
    }

    /**
     * Gosper's hack: next higher number with the same number of set bits,
     * or -1 if none exists within 63 bits.
     */
    public static long nextCombination(long n) {
        if (n <= 0) {
            return -1;
        }
        long lowest = n & -n;
        long ripple = n + lowest;
        if (ripple <= 0) {
            // Overflowed past 63 bits (ripple wrapped to Long.MIN_VALUE
            // or 0): no next combination fits, return the sentinel.
            return -1;
        }
        return (((ripple ^ n) >>> 2) / lowest) | ripple;
    }

    private static void checkIndex(int i) {
        if (i < 0 || i > 63) {
            throw new IndexOutOfBoundsException("bit index out of range: " + i);
        }
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    public static void main(String[] args) {
        check(countSetBits(29) == 4, "set bits in 29");
        check(countSetBits(0) == 0, "set bits in 0");
        check(isPowerOfTwo(16) && !isPowerOfTwo(29) && !isPowerOfTwo(0)
                && !isPowerOfTwo(-8), "power of two");
        check(getBit(29, 3) == 1 && getBit(29, 1) == 0, "get bit");
        check(setBit(29, 1) == 31, "set bit");
        check(unsetBit(29, 2) == 25, "unset bit");
        check(toggleBit(29, 0) == 28, "toggle bit");
        check(lowestSetBit(12) == 4 && lowestSetBit(0) == 0, "lowest set bit");
        check(lowestSetBitIndex(12) == 2 && lowestSetBitIndex(0) == -1,
                "lowest set bit index");
        check(highestSetBit(12) == 8 && highestSetBit(0) == 0, "highest set bit");
        check(bitLength(29) == 5 && bitLength(0) == 0 && bitLength(1) == 1,
                "bit length");
        check(submasks(0b101).equals(List.of(5L, 4L, 1L, 0L)), "submasks of 101");
        check(submasks(0).equals(List.of(0L)), "submasks of 0");
        check(submasks(Long.MIN_VALUE).equals(List.of(Long.MIN_VALUE, 0L)),
                "submasks of Long.MIN_VALUE in unsigned order");
        // Negative inputs: 64-bit two's-complement semantics (see class doc)
        check(countSetBits(-12) == 61, "set bits in -12");
        check(highestSetBit(-12) == Long.MIN_VALUE, "highest set bit of -12");
        check(bitLength(-12) == 64, "bit length of -12");
        check(nextCombination(0b0011) == 0b0101, "Gosper 0011 -> 0101");
        check(nextCombination(0b0110) == 0b1001, "Gosper 0110 -> 1001");
        check(nextCombination(0) == -1, "Gosper of 0");
        check(nextCombination(1L << 62) == -1,
                "Gosper overflow past 63 bits returns -1");
        try {
            getBit(1, 64);
            throw new AssertionError("expected IndexOutOfBoundsException");
        } catch (IndexOutOfBoundsException expected) {
            // Bit indices are 0..63 for long.
        }
        System.out.println("BitUtils: all checks passed");
    }
}
