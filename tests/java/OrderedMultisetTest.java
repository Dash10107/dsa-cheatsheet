import java.util.*;

public class OrderedMultisetTest {
    private static void check(boolean value, String message) {
        if (!value) throw new AssertionError(message);
    }

    private static void compare(Template.OrderedMultiset actual, List<Long> expected, long query) {
        check(actual.size() == expected.size(), "size");
        check(Objects.equals(actual.first(), expected.isEmpty() ? null : expected.get(0)), "first");
        check(Objects.equals(actual.last(), expected.isEmpty() ? null : expected.get(expected.size() - 1)), "last");
        int count = 0;
        Long lower = null, floor = null, ceiling = null, higher = null;
        for (long x : expected) {
            if (x == query) count++;
            if (x < query) lower = x;
            if (x <= query) floor = x;
            if (x >= query && ceiling == null) ceiling = x;
            if (x > query && higher == null) higher = x;
        }
        check(actual.count(query) == count, "count");
        check(Objects.equals(actual.lower(query), lower), "lower");
        check(Objects.equals(actual.floor(query), floor), "floor");
        check(Objects.equals(actual.ceiling(query), ceiling), "ceiling");
        check(Objects.equals(actual.higher(query), higher), "higher");
    }

    public static void main(String[] args) {
        Template.OrderedMultiset actual = new Template.OrderedMultiset();
        List<Long> expected = new ArrayList<>();
        Random random = new Random(100);
        long[] keys = {Long.MIN_VALUE, Long.MIN_VALUE + 1, -3, -1, 0, 1, 3,
                       Long.MAX_VALUE - 1, Long.MAX_VALUE};
        for (long key : keys) compare(actual, expected, key);
        for (int i = 0; i < 2000; i++) {
            long key = keys[random.nextInt(keys.length)];
            if (random.nextBoolean()) {
                actual.add(key);
                expected.add(key);
                Collections.sort(expected);
            } else {
                check(actual.removeOne(key) == expected.remove(Long.valueOf(key)), "removeOne");
            }
            for (long query : keys) compare(actual, expected, query);
            compare(actual, expected, 2);
        }
        while (!expected.isEmpty()) {
            long key = expected.remove(expected.size() - 1);
            check(actual.removeOne(key), "drain");
            compare(actual, expected, key);
        }
        for (long key : keys) {
            check(!actual.removeOne(key), "remove from empty");
            compare(actual, expected, key);
        }
    }
}
