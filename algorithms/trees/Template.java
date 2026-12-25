import java.util.*;

/**
 * Tree Algorithms templates.
 *
 * Nodes are 0 based. BinaryLiftingLCA preprocesses ancestors for O(log n)
 * LCA and distance queries. EulerTour flattens each subtree to a range.
 * Rerooting computes the sum of distances from every node. SmallToLarge
 * merges child sets into the largest child set for subtree queries.
 *
 * Time:  O(n log n) preprocessing for LCA, O(n) for the other templates
 * Space: O(n log n) for LCA, O(n) otherwise
 */
public class Template {
    static class Edge {
        final int to;
        final long weight;

        Edge(int to, long weight) {
            this.to = to;
            this.weight = weight;
        }
    }

    static List<List<Edge>> newGraph(int n) {
        List<List<Edge>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        return graph;
    }

    static void addEdge(List<List<Edge>> graph, int u, int v, long weight) {
        graph.get(u).add(new Edge(v, weight));
        graph.get(v).add(new Edge(u, weight));
    }

    static List<Integer> parentOrder(List<List<Edge>> graph, int root, int[] parent) {
        List<Integer> order = new ArrayList<>();
        ArrayDeque<Integer> stack = new ArrayDeque<>();
        Arrays.fill(parent, -2);
        parent[root] = -1;
        stack.push(root);
        while (!stack.isEmpty()) {
            int u = stack.pop();
            order.add(u);
            for (Edge e : graph.get(u)) {
                if (parent[e.to] == -2) {
                    parent[e.to] = u;
                    stack.push(e.to);
                }
            }
        }
        return order;
    }

    static class BinaryLiftingLCA {
        private final int n;
        private final int log;
        private final int[][] up;
        private final int[] depth;
        private final long[] distRoot;
        private final int[] tin;
        private final int[] tout;

        BinaryLiftingLCA(List<List<Edge>> graph, int root) {
            n = graph.size();
            int lg = 1;
            while ((1 << lg) <= n) lg++;
            log = lg;
            up = new int[log][n];
            depth = new int[n];
            distRoot = new long[n];
            tin = new int[n];
            tout = new int[n];
            int timer = 0;
            int[] parent = new int[n];
            Arrays.fill(parent, -2);
            parent[root] = root;
            ArrayDeque<int[]> stack = new ArrayDeque<>();
            stack.push(new int[]{root, 0});
            while (!stack.isEmpty()) {
                int[] frame = stack.pop();
                int u = frame[0];
                if (frame[1] == 1) {
                    tout[u] = timer;
                    continue;
                }
                tin[u] = timer++;
                stack.push(new int[]{u, 1});
                for (Edge e : graph.get(u)) {
                    if (parent[e.to] == -2) {
                        parent[e.to] = u;
                        depth[e.to] = depth[u] + 1;
                        distRoot[e.to] = distRoot[u] + e.weight;
                        stack.push(new int[]{e.to, 0});
                    }
                }
            }
            for (int i = 0; i < n; i++) up[0][i] = parent[i] == -2 ? i : parent[i];
            for (int j = 1; j < log; j++) {
                for (int i = 0; i < n; i++) up[j][i] = up[j - 1][up[j - 1][i]];
            }
        }

        boolean isAncestor(int u, int v) {
            return tin[u] <= tin[v] && tout[v] <= tout[u];
        }

        int kthAncestor(int u, int k) {
            for (int j = 0; j < log; j++) {
                if (((k >> j) & 1) == 1) u = up[j][u];
            }
            return u;
        }

        int lca(int u, int v) {
            if (isAncestor(u, v)) return u;
            if (isAncestor(v, u)) return v;
            for (int j = log - 1; j >= 0; j--) {
                int anc = up[j][u];
                if (!isAncestor(anc, v)) u = anc;
            }
            return up[0][u];
        }

        long distance(int u, int v) {
            int w = lca(u, v);
            return distRoot[u] + distRoot[v] - 2 * distRoot[w];
        }
    }

    static class EulerTour {
        final int[] tin;
        final int[] tout;
        final int[] euler;
        final int[] subtreeSize;

        EulerTour(List<List<Edge>> graph, int root) {
            int n = graph.size();
            tin = new int[n];
            tout = new int[n];
            euler = new int[n];
            subtreeSize = new int[n];
            int[] parent = new int[n];
            List<Integer> order = parentOrder(graph, root, parent);
            int timer = 0;
            for (int u : order) {
                tin[u] = timer;
                euler[timer++] = u;
            }
            for (int i = order.size() - 1; i >= 0; i--) {
                int u = order.get(i);
                subtreeSize[u] = 1;
                for (Edge e : graph.get(u)) {
                    if (parent[e.to] == u) subtreeSize[u] += subtreeSize[e.to];
                }
                tout[u] = tin[u] + subtreeSize[u];
            }
        }

        boolean isAncestor(int u, int v) {
            return tin[u] <= tin[v] && tin[v] < tout[u];
        }
    }

    static long[] sumOfDistancesRerooting(List<List<Edge>> graph, int root) {
        int n = graph.size();
        int[] parent = new int[n];
        long[] parentWeight = new long[n];
        List<Integer> order = new ArrayList<>();
        ArrayDeque<Integer> stack = new ArrayDeque<>();
        Arrays.fill(parent, -2);
        parent[root] = -1;
        stack.push(root);
        while (!stack.isEmpty()) {
            int u = stack.pop();
            order.add(u);
            for (Edge e : graph.get(u)) {
                if (parent[e.to] == -2) {
                    parent[e.to] = u;
                    parentWeight[e.to] = e.weight;
                    stack.push(e.to);
                }
            }
        }
        long[] size = new long[n];
        long[] down = new long[n];
        for (int i = order.size() - 1; i >= 0; i--) {
            int u = order.get(i);
            size[u] = 1;
            for (Edge e : graph.get(u)) {
                if (parent[e.to] == u) {
                    size[u] += size[e.to];
                    down[u] += down[e.to] + size[e.to] * e.weight;
                }
            }
        }
        long[] answer = new long[n];
        answer[root] = down[root];
        for (int u : order) {
            for (Edge e : graph.get(u)) {
                if (parent[e.to] == u) {
                    answer[e.to] = answer[u]
                        + (n - 2 * size[e.to]) * e.weight;
                }
            }
        }
        return answer;
    }

    static int[] distinctColorsSmallToLarge(
            List<List<Edge>> graph, int root, int[] color) {
        int n = graph.size();
        int[] parent = new int[n];
        List<Integer> order = parentOrder(graph, root, parent);
        List<Set<Integer>> sets = new ArrayList<>(Collections.nCopies(n, null));
        int[] answer = new int[n];
        for (int i = order.size() - 1; i >= 0; i--) {
            int u = order.get(i);
            Set<Integer> big = null;
            for (Edge e : graph.get(u)) {
                if (parent[e.to] == u) {
                    Set<Integer> child = sets.get(e.to);
                    if (big == null || child.size() > big.size()) {
                        if (big != null) child.addAll(big);
                        big = child;
                    } else {
                        big.addAll(child);
                    }
                }
            }
            if (big == null) big = new HashSet<>();
            big.add(color[u]);
            sets.set(u, big);
            answer[u] = big.size();
        }
        return answer;
    }

    private static void check(long actual, long expected, String label) {
        if (actual != expected) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    public static void main(String[] args) {
        List<List<Edge>> graph = newGraph(5);
        addEdge(graph, 0, 1, 1);
        addEdge(graph, 0, 2, 1);
        addEdge(graph, 1, 3, 1);
        addEdge(graph, 1, 4, 1);
        BinaryLiftingLCA lca = new BinaryLiftingLCA(graph, 0);
        check(lca.lca(3, 4), 1, "lca siblings");
        check(lca.lca(3, 2), 0, "lca root");
        check(lca.distance(3, 4), 2, "distance");
        check(lca.kthAncestor(3, 2), 0, "kth ancestor");
        EulerTour tour = new EulerTour(graph, 0);
        check(tour.subtreeSize[1], 3, "subtree size");
        if (!tour.isAncestor(1, 4) || tour.isAncestor(2, 4)) {
            throw new AssertionError("ancestor check");
        }
        long[] distances = sumOfDistancesRerooting(graph, 0);
        check(distances[0], 6, "reroot root");
        check(distances[1], 5, "reroot child");
        int[] distinct = distinctColorsSmallToLarge(
            graph, 0, new int[]{1, 2, 1, 3, 2});
        check(distinct[0], 3, "distinct root");
        check(distinct[1], 3, "distinct child");
        check(distinct[2], 1, "distinct leaf");
        System.out.println("All Tree Algorithms tests passed.");
    }
}
