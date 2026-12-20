import java.util.*;

/**
 * Graph Algorithms Template for Competitive Programming.
 * Includes:
 * 1. Dijkstra's Algorithm (with stale-entry skip)
 * 2. 0-1 BFS (using Deque)
 * 3. Bellman-Ford (with single-source negative cycle detection & reconstruction)
 * 4. Kahn's Topological Sort
 * 5. Kruskal's MST (with Disjoint Set Union)
 * 6. Tarjan's SCC (Strongly Connected Components, iterative DFS)
 * 7. Edge-ID-safe Tarjan's Bridges (handles parallel edges, iterative DFS)
 * 8. Floyd-Warshall (all-pairs shortest paths)
 */
public class Template {

    static final long INF = Long.MAX_VALUE;

    // Reserve Long.MAX_VALUE for unreachable paths and fail on unrepresentable negative sums.
    private static long addDistance(long distance, long weight) {
        if (weight > 0 && distance > Long.MAX_VALUE - weight) {
            return INF;
        }
        if (weight < 0 && distance < Long.MIN_VALUE - weight) {
            throw new ArithmeticException("path distance underflows long");
        }
        return distance + weight;
    }

    public static class Edge {
        public final int to;
        public final long weight;
        public final int id;

        public Edge(int to, long weight) {
            this(to, weight, -1);
        }

        public Edge(int to, long weight, int id) {
            this.to = to;
            this.weight = weight;
            this.id = id;
        }
    }

    public static class WeightedEdge {
        public final int u;
        public final int v;
        public final long weight;

        public WeightedEdge(int u, int v, long weight) {
            this.u = u;
            this.v = v;
            this.weight = weight;
        }
    }

    // =========================================================================
    // 1. Dijkstra's Algorithm (with stale-entry skip)
    // Time Complexity: O((V + E) log V)
    // =========================================================================
    public static long[] dijkstra(int n, List<List<Edge>> adj, int src) {
        long[] dist = new long[n];
        Arrays.fill(dist, INF);
        dist[src] = 0;

        // PriorityQueue storing {distance, node}
        PriorityQueue<long[]> pq = new PriorityQueue<>(Comparator.comparingLong(a -> a[0]));
        pq.offer(new long[]{0L, src});

        while (!pq.isEmpty()) {
            long[] cur = pq.poll();
            long d = cur[0];
            int u = (int) cur[1];

            // Stale-entry skip
            if (d != dist[u]) continue;

            for (Edge e : adj.get(u)) {
                long candidate = addDistance(dist[u], e.weight);
                if (candidate < dist[e.to]) {
                    dist[e.to] = candidate;
                    pq.offer(new long[]{dist[e.to], e.to});
                }
            }
        }
        return dist;
    }

    // =========================================================================
    // 2. 0-1 BFS (using Deque)
    // Time Complexity: O(V + E)
    // Precondition: All edge weights must be 0 or 1.
    // =========================================================================
    public static int[] zeroOneBfs(int n, List<List<Edge>> adj, int src) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE / 2);
        dist[src] = 0;

        Deque<Integer> dq = new ArrayDeque<>();
        dq.addFirst(src);

        while (!dq.isEmpty()) {
            int u = dq.pollFirst();

            for (Edge e : adj.get(u)) {
                int w = (int) e.weight;
                if (dist[u] + w < dist[e.to]) {
                    dist[e.to] = dist[u] + w;
                    if (w == 0) {
                        dq.addFirst(e.to);
                    } else {
                        dq.addLast(e.to);
                    }
                }
            }
        }
        return dist;
    }

    // =========================================================================
    // 3. Bellman-Ford (single-source negative cycle detection & reconstruction)
    // Time Complexity: O(V * E)
    // Note: Only detects negative cycles reachable from `src` (single-source).
    // =========================================================================
    public static class BellmanFordResult {
        public final long[] dist;
        public final List<Integer> negativeCycle; // Empty if no reachable negative cycle

        public BellmanFordResult(long[] dist, List<Integer> negativeCycle) {
            this.dist = dist;
            this.negativeCycle = negativeCycle;
        }

        public boolean hasNegativeCycle() {
            return !negativeCycle.isEmpty();
        }
    }

    public static BellmanFordResult bellmanFord(int n, List<WeightedEdge> edges, int src) {
        long[] dist = new long[n];
        int[] parent = new int[n];
        Arrays.fill(dist, INF);
        Arrays.fill(parent, -1);
        dist[src] = 0;

        int lastUpdated = -1;
        for (int i = 0; i < n; i++) {
            lastUpdated = -1;
            for (WeightedEdge e : edges) {
                if (dist[e.u] != INF) {
                    long candidate = addDistance(dist[e.u], e.weight);
                    if (candidate >= dist[e.v]) continue;
                    dist[e.v] = candidate;
                    parent[e.v] = e.u;
                    lastUpdated = e.v;
                }
            }
            if (lastUpdated == -1) break;
        }

        if (lastUpdated == -1) {
            return new BellmanFordResult(dist, Collections.emptyList());
        }

        // Reconstruct negative cycle
        int x = lastUpdated;
        for (int i = 0; i < n; i++) {
            x = parent[x];
        }

        List<Integer> cycle = new ArrayList<>();
        for (int cur = x; ; cur = parent[cur]) {
            cycle.add(cur);
            if (cur == x && cycle.size() > 1) break;
        }
        Collections.reverse(cycle);
        return new BellmanFordResult(dist, cycle);
    }

    // =========================================================================
    // 4. Floyd-Warshall (all-pairs shortest paths)
    // Time Complexity: O(V^3)
    // =========================================================================
    public static long[][] floydWarshall(int n, List<WeightedEdge> edges) {
        long[][] dist = new long[n][n];
        for (long[] row : dist) Arrays.fill(row, INF);
        for (int i = 0; i < n; i++) dist[i][i] = 0;
        for (WeightedEdge edge : edges) {
            dist[edge.u][edge.v] = Math.min(dist[edge.u][edge.v], edge.weight);
        }

        for (int k = 0; k < n; k++) {
            for (int i = 0; i < n; i++) {
                if (dist[i][k] == INF) continue;
                for (int j = 0; j < n; j++) {
                    if (dist[k][j] == INF) continue;
                    long candidate = addDistance(dist[i][k], dist[k][j]);
                    if (candidate < dist[i][j]) dist[i][j] = candidate;
                }
            }
        }
        return dist;
    }

    // =========================================================================
    // 5. Kahn's Topological Sort
    // Time Complexity: O(V + E)
    // Returns empty list if the graph contains a cycle.
    // =========================================================================
    public static List<Integer> kahnTopoSort(int n, List<List<Integer>> adj) {
        int[] inDegree = new int[n];
        for (int u = 0; u < n; u++) {
            for (int v : adj.get(u)) {
                inDegree[v]++;
            }
        }

        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }

        List<Integer> order = new ArrayList<>(n);
        while (!q.isEmpty()) {
            int u = q.poll();
            order.add(u);
            for (int v : adj.get(u)) {
                if (--inDegree[v] == 0) {
                    q.offer(v);
                }
            }
        }

        return order.size() == n ? order : Collections.emptyList();
    }

    // =========================================================================
    // 6. Kruskal's MST (with Disjoint Set Union / DSU)
    // Time Complexity: O(E log E)
    // Throws IllegalStateException if the graph is disconnected (no MST exists).
    // =========================================================================
    public static class DSU {
        private final int[] parent;
        private final int[] size;

        public DSU(int n) {
            parent = new int[n];
            size = new int[n];
            for (int i = 0; i < n; i++) {
                parent[i] = i;
                size[i] = 1;
            }
        }

        public int find(int x) {
            if (parent[x] != x) {
                parent[x] = find(parent[x]);
            }
            return parent[x];
        }

        public boolean union(int a, int b) {
            a = find(a);
            b = find(b);
            if (a == b) return false;
            if (size[a] < size[b]) {
                int tmp = a;
                a = b;
                b = tmp;
            }
            parent[b] = a;
            size[a] += size[b];
            return true;
        }
    }

    public static class MSTResult {
        public final long totalWeight;
        public final List<WeightedEdge> edges;

        public MSTResult(long totalWeight, List<WeightedEdge> edges) {
            this.totalWeight = totalWeight;
            this.edges = edges;
        }
    }

    public static MSTResult kruskalMST(int n, List<WeightedEdge> edges) {
        List<WeightedEdge> sorted = new ArrayList<>(edges);
        sorted.sort(Comparator.comparingLong(e -> e.weight));

        DSU dsu = new DSU(n);
        long totalWeight = 0;
        List<WeightedEdge> mstEdges = new ArrayList<>();

        for (WeightedEdge e : sorted) {
            if (dsu.union(e.u, e.v)) {
                totalWeight += e.weight;
                mstEdges.add(e);
            }
        }

        if (n > 0 && mstEdges.size() != n - 1) {
            throw new IllegalStateException("Graph is disconnected; no spanning tree exists.");
        }

        return new MSTResult(totalWeight, mstEdges);
    }

    // =========================================================================
    // 7. Tarjan's SCC (Strongly Connected Components) - Iterative DFS
    // Time Complexity: O(V + E)
    // =========================================================================
    public static class TarjanSCC {
        private final List<List<Integer>> adj;
        private final int[] disc, low, compId;
        private final boolean[] inStack;
        private final Deque<Integer> tarjanStack = new ArrayDeque<>();
        private int timer = 0;
        private int compCount = 0;

        public TarjanSCC(int n, List<List<Integer>> adj) {
            List<List<Integer>> normalizedAdj = new ArrayList<>(n);
            for (int i = 0; i < n; i++) {
                normalizedAdj.add(new ArrayList<>(adj.get(i)));
            }
            this.adj = normalizedAdj;
            this.disc = new int[n];
            this.low = new int[n];
            this.compId = new int[n];
            this.inStack = new boolean[n];
            Arrays.fill(disc, -1);
            Arrays.fill(compId, -1);

            for (int i = 0; i < n; i++) {
                if (disc[i] == -1) dfsIterative(i);
            }
        }

        private void dfsIterative(int start) {
            Deque<int[]> callStack = new ArrayDeque<>();
            disc[start] = low[start] = timer++;
            tarjanStack.push(start);
            inStack[start] = true;
            // Frame: {node, nextEdgeIndex}
            callStack.push(new int[]{start, 0});

            while (!callStack.isEmpty()) {
                int[] frame = callStack.peek();
                int u = frame[0];
                int idx = frame[1];
                List<Integer> neighbors = adj.get(u);

                if (idx < neighbors.size()) {
                    frame[1]++;
                    int v = neighbors.get(idx);
                    if (disc[v] == -1) {
                        disc[v] = low[v] = timer++;
                        tarjanStack.push(v);
                        inStack[v] = true;
                        callStack.push(new int[]{v, 0});
                    } else if (inStack[v]) {
                        low[u] = Math.min(low[u], disc[v]);
                    }
                } else {
                    callStack.pop();
                    if (low[u] == disc[u]) {
                        while (true) {
                            int node = tarjanStack.pop();
                            inStack[node] = false;
                            compId[node] = compCount;
                            if (node == u) break;
                        }
                        compCount++;
                    }
                    if (!callStack.isEmpty()) {
                        int parent = callStack.peek()[0];
                        low[parent] = Math.min(low[parent], low[u]);
                    }
                }
            }
        }

        public int[] getComponentIds() {
            return compId;
        }

        public int getComponentCount() {
            return compCount;
        }
    }

    // =========================================================================
    // 8. Edge-ID-safe Tarjan's Bridges (handles parallel edges) - Iterative DFS
    // Time Complexity: O(V + E)
    // Each undirected edge (u, v) must be added to both adj[u] and adj[v]
    // with the SAME unique edge id.
    // =========================================================================
    public static class TarjanBridges {
        private final List<List<Edge>> adj;
        private final int[] disc, low;
        private final List<Integer> bridgeEdgeIds = new ArrayList<>();
        private int timer = 0;

        public TarjanBridges(int n, List<List<Edge>> adj) {
            List<List<Edge>> normalizedAdj = new ArrayList<>(n);
            this.disc = new int[n];
            this.low = new int[n];
            Arrays.fill(disc, -1);

            Map<Integer, Integer> edgeIdCounts = new HashMap<>();
            for (int i = 0; i < n; i++) {
                List<Edge> neighbors = adj.get(i);
                normalizedAdj.add(new ArrayList<>(neighbors));
                for (Edge edge : neighbors) {
                    if (edge.id == -1) {
                        throw new IllegalArgumentException(
                                "every undirected edge must have a unique edge id");
                    }
                    edgeIdCounts.merge(edge.id, 1, Integer::sum);
                }
            }
            this.adj = normalizedAdj;
            for (int count : edgeIdCounts.values()) {
                if (count != 2) {
                    throw new IllegalArgumentException(
                            "each undirected edge id must appear exactly twice");
                }
            }

            for (int i = 0; i < n; i++) {
                if (disc[i] == -1) dfsIterative(i);
            }
        }

        private void dfsIterative(int start) {
            Deque<int[]> callStack = new ArrayDeque<>();
            disc[start] = low[start] = timer++;
            // Frame: {node, parentEdgeId, nextEdgeIndex}
            callStack.push(new int[]{start, -1, 0});

            while (!callStack.isEmpty()) {
                int[] frame = callStack.peek();
                int u = frame[0];
                int parentEdgeId = frame[1];
                int idx = frame[2];
                List<Edge> neighbors = adj.get(u);

                if (idx < neighbors.size()) {
                    frame[2]++;
                    Edge e = neighbors.get(idx);
                    if (e.id == parentEdgeId) continue;

                    int v = e.to;
                    if (disc[v] == -1) {
                        disc[v] = low[v] = timer++;
                        callStack.push(new int[]{v, e.id, 0});
                    } else {
                        low[u] = Math.min(low[u], disc[v]);
                    }
                } else {
                    callStack.pop();
                    if (!callStack.isEmpty()) {
                        int parent = callStack.peek()[0];
                        low[parent] = Math.min(low[parent], low[u]);
                        if (low[u] > disc[parent]) {
                            bridgeEdgeIds.add(parentEdgeId);
                        }
                    }
                }
            }
        }

        public List<Integer> getBridgeEdgeIds() {
            return bridgeEdgeIds;
        }
    }

    // BEGIN TEMPLATE SMOKE TESTS
    public static void main(String[] args) {
        List<List<Edge>> weighted = new ArrayList<>();
        for (int i = 0; i < 4; i++) weighted.add(new ArrayList<>());
        weighted.get(0).add(new Edge(1, 4));
        weighted.get(0).add(new Edge(2, 1));
        weighted.get(2).add(new Edge(1, 2));
        weighted.get(1).add(new Edge(3, 1));
        weighted.get(2).add(new Edge(3, 5));
        require(Arrays.equals(dijkstra(4, weighted, 0), new long[]{0, 3, 1, 4}), "Dijkstra");
        require(Arrays.equals(
                dijkstra(3, List.of(
                        List.of(new Edge(1, 3_000_000_000_000_000_000L)),
                        List.of(new Edge(2, 3_000_000_000_000_000_000L)),
                        List.of()), 0),
                new long[]{0, 3_000_000_000_000_000_000L, 6_000_000_000_000_000_000L}),
                "Dijkstra large path");
        require(Arrays.equals(
                dijkstra(3, List.of(
                        List.of(new Edge(1, 1), new Edge(2, 2)),
                        List.of(new Edge(2, Long.MAX_VALUE)),
                        List.of()), 0),
                new long[]{0, 1, 2}), "Dijkstra positive overflow candidate");

        List<List<Edge>> binaryWeighted = new ArrayList<>();
        for (int i = 0; i < 4; i++) binaryWeighted.add(new ArrayList<>());
        binaryWeighted.get(0).add(new Edge(1, 0));
        binaryWeighted.get(0).add(new Edge(2, 1));
        binaryWeighted.get(1).add(new Edge(2, 1));
        binaryWeighted.get(1).add(new Edge(3, 1));
        binaryWeighted.get(2).add(new Edge(3, 0));
        require(Arrays.equals(zeroOneBfs(4, binaryWeighted, 0), new int[]{0, 0, 1, 1}), "0-1 BFS");

        BellmanFordResult bellmanFord = bellmanFord(
                3,
                List.of(new WeightedEdge(0, 1, 1), new WeightedEdge(1, 2, -3),
                        new WeightedEdge(2, 0, 1)),
                0);
        require(bellmanFord.hasNegativeCycle()
                && bellmanFord.negativeCycle.get(0).equals(
                        bellmanFord.negativeCycle.get(bellmanFord.negativeCycle.size() - 1)),
                "Bellman-Ford negative cycle");
        BellmanFordResult acyclicLarge = bellmanFord(
                3,
                List.of(new WeightedEdge(0, 1, 1), new WeightedEdge(0, 2, 2),
                        new WeightedEdge(1, 2, Long.MAX_VALUE)),
                0);
        require(!acyclicLarge.hasNegativeCycle() && acyclicLarge.dist[2] == 2,
                "Bellman-Ford positive overflow candidate");
        BellmanFordResult acyclicNegative = bellmanFord(
                2, List.of(new WeightedEdge(0, 1, -4_000_000_000_000_000_001L)), 0);
        require(!acyclicNegative.hasNegativeCycle()
                && acyclicNegative.dist[1] == -4_000_000_000_000_000_001L,
                "Bellman-Ford large negative acyclic path");
        boolean rejectedUnderflow = false;
        try {
            bellmanFord(3, List.of(
                    new WeightedEdge(0, 1, Long.MIN_VALUE),
                    new WeightedEdge(1, 2, -1)), 0);
        } catch (ArithmeticException expected) {
            rejectedUnderflow = true;
        }
        require(rejectedUnderflow, "Bellman-Ford rejects unrepresentable path");

        long[][] allPairs = floydWarshall(3, List.of(
                new WeightedEdge(0, 1, 3_000_000_000_000_000_000L),
                new WeightedEdge(1, 2, 3_000_000_000_000_000_000L)));
        require(allPairs[0][2] == 6_000_000_000_000_000_000L && allPairs[2][0] == INF,
                "Floyd-Warshall");

        List<List<Integer>> dag = List.of(List.of(1, 2), List.of(3), List.of(3), List.of());
        List<Integer> order = kahnTopoSort(4, dag);
        int[] position = new int[4];
        for (int i = 0; i < order.size(); i++) position[order.get(i)] = i;
        require(order.size() == 4, "Kahn topological sort size");
        for (int u = 0; u < dag.size(); u++) {
            for (int v : dag.get(u)) require(position[u] < position[v], "Kahn topological order");
        }
        require(kahnTopoSort(2, List.of(List.of(1), List.of(0))).isEmpty(), "Kahn cycle detection");

        MSTResult mst = kruskalMST(4, List.of(
                new WeightedEdge(0, 1, 1), new WeightedEdge(1, 2, 2),
                new WeightedEdge(2, 3, 3), new WeightedEdge(0, 3, 10)));
        require(mst.totalWeight == 6 && mst.edges.size() == 3, "Kruskal MST");

        List<List<Integer>> linkedAdj = new ArrayList<>();
        linkedAdj.add(new LinkedList<>(List.of(1)));
        linkedAdj.add(new LinkedList<>(List.of(2)));
        linkedAdj.add(new LinkedList<>(List.of(0, 3)));
        linkedAdj.add(new LinkedList<>());
        TarjanSCC scc = new TarjanSCC(4, linkedAdj);
        int[] componentIds = scc.getComponentIds();
        require(scc.getComponentCount() == 2
                && componentIds[0] == componentIds[1]
                && componentIds[1] == componentIds[2]
                && componentIds[2] != componentIds[3], "Tarjan SCC");

        List<List<Edge>> undirected = new ArrayList<>();
        for (int i = 0; i < 3; i++) undirected.add(new LinkedList<>());
        undirected.get(0).add(new Edge(1, 1, 10));
        undirected.get(1).add(new Edge(0, 1, 10));
        undirected.get(0).add(new Edge(1, 1, 11));
        undirected.get(1).add(new Edge(0, 1, 11));
        undirected.get(1).add(new Edge(2, 1, 12));
        undirected.get(2).add(new Edge(1, 1, 12));
        require(new TarjanBridges(3, undirected).getBridgeEdgeIds().equals(List.of(12)),
                "Tarjan bridges with parallel edges");

        List<List<Edge>> missingIds = List.of(
                List.of(new Edge(1, 1)),
                List.of(new Edge(0, 1)));
        boolean rejectedMissingId = false;
        try {
            new TarjanBridges(2, missingIds);
        } catch (IllegalArgumentException expected) {
            rejectedMissingId = true;
        }
        require(rejectedMissingId, "Tarjan bridges missing edge-ID validation");
    }

    private static void require(boolean condition, String algorithm) {
        if (!condition) throw new AssertionError(algorithm + " smoke test failed");
    }
    // END TEMPLATE SMOKE TESTS
}