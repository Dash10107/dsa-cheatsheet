import java.util.*;

/**
 * Advanced Disjoint Set (Union-Find) variants.
 * WeightedDSU: maintains val[v] - val[u] == w, detects contradictions.
 * RollbackDSU: undoable union-by-size with snapshot()/rollback().
 */
public class AdvancedDsu {

    static class WeightedDSU {
        private final int[] parent;
        private final int[] size;
        private final long[] potential;

        public WeightedDSU(int n) {
            parent = new int[n];
            size = new int[n];
            potential = new long[n];
            for (int i = 0; i < n; i++) {
                parent[i] = i;
                size[i] = 1;
            }
        }

        public int find(int x) {
            if (parent[x] == x) return x;
            int p = parent[x];
            int root = find(p);
            potential[x] += potential[p];
            parent[x] = root;
            return root;
        }

        private long pot(int x) {
            find(x);
            return potential[x];
        }

        public boolean unite(int u, int v, long delta) {
            long pu = pot(u), pv = pot(v);
            int ru = find(u), rv = find(v);
            if (ru == rv) return pv - pu == delta;
            if (size[ru] < size[rv]) {
                parent[ru] = rv;
                potential[ru] = pv - pu - delta;
                size[rv] += size[ru];
            } else {
                parent[rv] = ru;
                potential[rv] = pu + delta - pv;
                size[ru] += size[rv];
            }
            return true;
        }

        public Long diff(int u, int v) {
            long pu = pot(u), pv = pot(v);
            if (find(u) != find(v)) return null;
            return pv - pu;
        }
    }

    static class RollbackDSU {
        private final int[] parent;
        private final int[] size;
        private int components;
        private final Deque<int[]> history = new ArrayDeque<>();

        public RollbackDSU(int n) {
            parent = new int[n];
            size = new int[n];
            components = n;
            for (int i = 0; i < n; i++) {
                parent[i] = i;
                size[i] = 1;
            }
        }

        public int find(int x) {
            while (parent[x] != x) x = parent[x];
            return x;
        }

        public boolean union(int u, int v) {
            int ru = find(u), rv = find(v);
            if (ru == rv) return false;
            if (size[ru] < size[rv]) {
                int t = ru; ru = rv; rv = t;
            }
            parent[rv] = ru;
            size[ru] += size[rv];
            components--;
            history.push(new int[]{rv, ru});
            return true;
        }

        public int snapshot() {
            return history.size();
        }

        public void rollback(int snap) {
            while (history.size() > snap) {
                int[] last = history.pop();
                int child = last[0], par = last[1];
                parent[child] = child;
                size[par] -= size[child];
                components++;
            }
        }

        public int getComponents() {
            return components;
        }
    }

    public static void main(String[] args) {
        WeightedDSU wd = new WeightedDSU(4);
        if (!wd.unite(0, 1, 5) || !wd.unite(1, 2, 3)) throw new AssertionError("unite failed");
        if (wd.diff(0, 2) == null || wd.diff(0, 2) != 8) throw new AssertionError("diff != 8");
        if (wd.unite(0, 2, 7)) throw new AssertionError("contradiction not detected");

        RollbackDSU rd = new RollbackDSU(4);
        rd.union(0, 1);
        int snap = rd.snapshot();
        rd.union(1, 2);
        if (rd.getComponents() != 2) throw new AssertionError("components != 2");
        rd.rollback(snap);
        if (rd.getComponents() != 3 || rd.find(0) == rd.find(2)) throw new AssertionError("rollback failed");

        System.out.println("Advanced DSU smoke test passed.");
    }
}