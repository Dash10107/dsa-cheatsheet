import java.util.*;

/**
 * Ordered multiset of long keys, backed by a TreeMap of key frequencies.
 * Neighbor queries return null when no qualifying key exists.
 * Time: O(log D) per operation except O(1) size(), where D is the number
 * of distinct keys. Space: O(D). Does not support rank or kth queries.
 */
public class Template {
    static class OrderedMultiset {
        private final TreeMap<Long, Integer> counts = new TreeMap<>();
        private int size = 0;

        void add(long x) {
            counts.merge(x, 1, Integer::sum);
            size++;
        }

        // Remove one occurrence, returning false if x is absent.
        boolean removeOne(long x) {
            Integer count = counts.get(x);
            if (count == null) return false;
            if (count == 1) counts.remove(x);
            else counts.put(x, count - 1);
            size--;
            return true;
        }

        int count(long x) {
            return counts.getOrDefault(x, 0);
        }

        Long first() {
            return counts.isEmpty() ? null : counts.firstKey();
        }

        Long last() {
            return counts.isEmpty() ? null : counts.lastKey();
        }

        Long ceiling(long x) { return counts.ceilingKey(x); }
        Long floor(long x) { return counts.floorKey(x); }
        Long higher(long x) { return counts.higherKey(x); }
        Long lower(long x) { return counts.lowerKey(x); }

        int size() { return size; }
    }

    // BEGIN TEMPLATE SMOKE TESTS
    private static void require(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }

    public static void main(String[] args) {
        OrderedMultiset ms = new OrderedMultiset();
        require(ms.size() == 0 && ms.count(9) == 0 && !ms.removeOne(9), "empty size/count/remove");
        require(ms.first() == null && ms.last() == null, "empty endpoints");
        require(ms.ceiling(0) == null && ms.floor(0) == null && ms.higher(0) == null && ms.lower(0) == null,
                "empty neighbors");

        for (long x : new long[]{Long.MAX_VALUE, -2, 5, 5, Long.MIN_VALUE}) ms.add(x);
        require(ms.size() == 5 && ms.count(5) == 2 && ms.count(4) == 0, "duplicates");
        require(Objects.equals(ms.first(), Long.MIN_VALUE) && Objects.equals(ms.last(), Long.MAX_VALUE),
                "long endpoints");
        require(Objects.equals(ms.ceiling(5), 5L) && Objects.equals(ms.floor(5), 5L), "inclusive neighbors");
        require(Objects.equals(ms.higher(5), Long.MAX_VALUE) && Objects.equals(ms.lower(5), -2L),
                "strict neighbors ignore duplicates");
        require(Objects.equals(ms.ceiling(0), 5L) && Objects.equals(ms.floor(0), -2L), "absent key neighbors");
        require(ms.lower(Long.MIN_VALUE) == null && ms.higher(Long.MAX_VALUE) == null, "no neighbor past bounds");
        require(Objects.equals(ms.ceiling(Long.MIN_VALUE), Long.MIN_VALUE)
                && Objects.equals(ms.floor(Long.MAX_VALUE), Long.MAX_VALUE), "inclusive long bounds");

        require(!ms.removeOne(4) && ms.size() == 5, "absent removal");
        require(ms.removeOne(5) && ms.count(5) == 1 && ms.size() == 4, "remove one duplicate");
        require(ms.removeOne(5) && ms.count(5) == 0 && ms.size() == 3 && !ms.removeOne(5), "remove last duplicate");
        require(Objects.equals(ms.ceiling(5), Long.MAX_VALUE) && Objects.equals(ms.floor(5), -2L), "deleted key");
        require(ms.removeOne(Long.MIN_VALUE) && Objects.equals(ms.first(), -2L), "remove minimum");
        require(ms.removeOne(Long.MAX_VALUE) && Objects.equals(ms.last(), -2L), "remove maximum");
        require(ms.removeOne(-2) && ms.size() == 0 && ms.first() == null && ms.last() == null, "drain");
        ms.add(5);
        require(ms.size() == 1 && ms.count(5) == 1, "reuse after drain");
        System.out.println("OrderedMultiset Java smoke test passed.");
    }
    // END TEMPLATE SMOKE TESTS
}
