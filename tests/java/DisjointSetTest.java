import java.lang.reflect.Field;
import java.util.*;

public class DisjointSetTest {
    private static void check(boolean value) {
        if (!value) throw new AssertionError();
    }

    private static void checkFails(Runnable action) {
        try {
            action.run();
        } catch (RuntimeException expected) {
            return;
        }
        throw new AssertionError();
    }

    // The parent array shows the optimizations, which don't change any result.
    private static int[] parents(Template.DisjointSet ds) throws ReflectiveOperationException {
        Field parent = Template.DisjointSet.class.getDeclaredField("parent");
        parent.setAccessible(true);
        return (int[]) parent.get(ds);
    }

    public static void main(String[] args) throws ReflectiveOperationException {
        Template.DisjointSet empty = new Template.DisjointSet(0);
        check(empty.getComponents() == 0);

        Template.DisjointSet single = new Template.DisjointSet(1);
        single.union(0, 0);
        check(single.find(0) == 0 && single.connected(0, 0));
        check(single.getComponents() == 1 && single.getSize(0) == 1);

        Template.DisjointSet ds = new Template.DisjointSet(6);
        ds.union(0, 1);
        ds.union(2, 3);
        check(!ds.connected(0, 2) && ds.getComponents() == 4);
        ds.union(1, 2);
        check(ds.connected(0, 3) && ds.getComponents() == 3 && ds.getSize(3) == 4);
        ds.union(3, 0); // already connected
        ds.union(5, 5);
        check(ds.getComponents() == 3 && ds.getSize(0) == 4 && ds.getSize(5) == 1);

        // Path compression: find(3) links 3 straight to the root instead of through 2.
        Template.DisjointSet path = new Template.DisjointSet(4);
        path.union(0, 1);
        path.union(2, 3);
        path.union(0, 2);
        check(parents(path)[3] == 2);
        check(path.find(3) == 0 && parents(path)[3] == 0);

        // Union by rank: the lower tree goes below the higher one, in both argument orders.
        for (int[] pair : new int[][]{{0, 2}, {2, 0}}) {
            Template.DisjointSet rank = new Template.DisjointSet(3);
            rank.union(0, 1);
            rank.union(pair[0], pair[1]);
            check(parents(rank)[0] == 0 && parents(rank)[2] == 0);
        }

        // Negative and out-of-range input fails instead of giving a wrong answer.
        checkFails(() -> new Template.DisjointSet(-1));
        checkFails(() -> ds.find(-1));
        checkFails(() -> ds.find(6));
        checkFails(() -> ds.union(0, 6));

        check(Template.countComponents(0, new int[][]{}) == 0);
        check(Template.countComponents(4, new int[][]{}) == 4);
        check(Template.countComponents(5, new int[][]{{0, 1}, {1, 0}, {1, 2}, {3, 3}}) == 3);

        check(Template.validTree(1, new int[][]{}));
        check(!Template.validTree(2, new int[][]{}));
        check(Template.validTree(5, new int[][]{{0, 1}, {0, 2}, {0, 3}, {1, 4}}));
        check(!Template.validTree(4, new int[][]{{0, 1}, {1, 2}, {2, 0}})); // cycle, node 3 alone
        check(!Template.validTree(3, new int[][]{{0, 1}, {1, 2}, {2, 0}}));
        check(!Template.validTree(2, new int[][]{{1, 1}}));

        check(Template.findCircleNum(new int[][]{}) == 0);
        check(Template.findCircleNum(new int[][]{{1}}) == 1);
        check(Template.findCircleNum(new int[][]{{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}) == 2);

        // A long chain must not overflow the stack in the recursive find.
        int n = 200_000;
        Template.DisjointSet chain = new Template.DisjointSet(n);
        for (int i = 1; i < n; i++) chain.union(i - 1, i);
        check(chain.connected(0, n - 1) && chain.getComponents() == 1 && chain.getSize(n / 2) == n);

        // Compare random unions with a simple labelling of the components.
        Random random = new Random(42);
        for (int round = 0; round < 50; round++) {
            int size = 1 + random.nextInt(30);
            int[] label = new int[size];
            for (int i = 0; i < size; i++) label[i] = i;
            Template.DisjointSet actual = new Template.DisjointSet(size);
            for (int step = 0; step < 40; step++) {
                int x = random.nextInt(size), y = random.nextInt(size);
                actual.union(x, y);
                int from = label[y], to = label[x];
                for (int i = 0; i < size; i++) if (label[i] == from) label[i] = to;

                int a = random.nextInt(size), b = random.nextInt(size), sizeOfA = 0;
                Set<Integer> labels = new HashSet<>();
                for (int value : label) {
                    labels.add(value);
                    if (value == label[a]) sizeOfA++;
                }
                check(actual.connected(a, b) == (label[a] == label[b]));
                check(actual.getSize(a) == sizeOfA);
                check(actual.getComponents() == labels.size());
            }
        }
    }
}
