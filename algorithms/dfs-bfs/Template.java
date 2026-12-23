import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.util.*;

public class Template {
    static class Graph {
        private int vertices;
        private List<List<Integer>> adjList;
        
        public Graph(int v) {
            vertices = v;
            adjList = new ArrayList<>();
            for (int i = 0; i < v; i++) {
                adjList.add(new ArrayList<>());
            }
        }
        
        public void addEdge(int u, int v) {
            adjList.get(u).add(v);
            adjList.get(v).add(u); // For undirected graph
        }
        
        // DFS using recursion
        public void dfsRecursive(int start, boolean[] visited) {
            visited[start] = true;
            System.out.print(start + " ");
            
            for (int neighbor : adjList.get(start)) {
                if (!visited[neighbor]) {
                    dfsRecursive(neighbor, visited);
                }
            }
        }
        
        // DFS using stack
        public void dfsIterative(int start) {
            boolean[] visited = new boolean[vertices];
            Stack<Integer> stack = new Stack<>();
            stack.push(start);
            
            while (!stack.isEmpty()) {
                int current = stack.pop();
                
                if (!visited[current]) {
                    visited[current] = true;
                    System.out.print(current + " ");
                    
                    for (int neighbor : adjList.get(current)) {
                        if (!visited[neighbor]) {
                            stack.push(neighbor);
                        }
                    }
                }
            }
        }
        
        // BFS using queue
        public void bfs(int start) {
            boolean[] visited = new boolean[vertices];
            Queue<Integer> queue = new LinkedList<>();
            queue.offer(start);
            visited[start] = true;
            
            while (!queue.isEmpty()) {
                int current = queue.poll();
                System.out.print(current + " ");
                
                for (int neighbor : adjList.get(current)) {
                    if (!visited[neighbor]) {
                        visited[neighbor] = true;
                        queue.offer(neighbor);
                    }
                }
            }
        }
        
        // Check if graph is connected
        public boolean isConnected() {
            if (vertices == 0) return false;
            boolean[] visited = new boolean[vertices];
            dfsRecursive(0, visited);
            
            for (boolean v : visited) {
                if (!v) return false;
            }
            return true;
        }
        
        // Count connected components
        public int countConnectedComponents() {
            boolean[] visited = new boolean[vertices];
            int components = 0;
            
            for (int i = 0; i < vertices; i++) {
                if (!visited[i]) {
                    dfsRecursive(i, visited);
                    components++;
                }
            }
            return components;
        }
    }
    
    static class TreeNode {
        int val;
        List<TreeNode> children;
        
        TreeNode(int x) {
            val = x;
            children = new ArrayList<>();
        }
    }
    
    static class TreeTraversal {
        // DFS Traversals for binary tree
        public static List<Integer> preorderTraversal(TreeNode root) {
            List<Integer> result = new ArrayList<>();
            if (root == null) return result;
            
            Stack<TreeNode> stack = new Stack<>();
            stack.push(root);
            
            while (!stack.isEmpty()) {
                TreeNode node = stack.pop();
                result.add(node.val);
                
                // Push children in reverse order
                for (int i = node.children.size() - 1; i >= 0; i--) {
                    stack.push(node.children.get(i));
                }
            }
            return result;
        }
        
        public static List<Integer> inorderTraversal(TreeNode root) {
            List<Integer> result = new ArrayList<>();
            Stack<TreeNode> stack = new Stack<>();
            TreeNode current = root;
            
            while (current != null || !stack.isEmpty()) {
                while (current != null) {
                    stack.push(current);
                    current = current.children.isEmpty() ? null : current.children.get(0);
                }
                current = stack.pop();
                result.add(current.val);
                current = current.children.size() > 1 ? current.children.get(1) : null;
            }
            return result;
        }
        
        public static List<Integer> postorderTraversal(TreeNode root) {
            List<Integer> result = new ArrayList<>();
            if (root == null) return result;
            
            Stack<TreeNode> stack = new Stack<>();
            stack.push(root);
            
            while (!stack.isEmpty()) {
                TreeNode node = stack.pop();
                result.add(0, node.val); // Add to beginning
                
                for (TreeNode child : node.children) {
                    stack.push(child);
                }
            }
            return result;
        }
        
        // Level order traversal (BFS)
        public static List<List<Integer>> levelOrder(TreeNode root) {
            List<List<Integer>> result = new ArrayList<>();
            if (root == null) return result;
            
            Queue<TreeNode> queue = new LinkedList<>();
            queue.offer(root);
            
            while (!queue.isEmpty()) {
                int size = queue.size();
                List<Integer> level = new ArrayList<>();
                
                for (int i = 0; i < size; i++) {
                    TreeNode node = queue.poll();
                    level.add(node.val);
                    
                    for (TreeNode child : node.children) {
                        queue.offer(child);
                    }
                }
                result.add(level);
            }
            return result;
        }
        
        // Tree height/depth
        public static int maxDepth(TreeNode root) {
            if (root == null) return 0;
            
            int maxChildDepth = 0;
            for (TreeNode child : root.children) {
                maxChildDepth = Math.max(maxChildDepth, maxDepth(child));
            }
            return 1 + maxChildDepth;
        }
        
        // Check if tree is balanced
        public static boolean isBalanced(TreeNode root) {
            return checkHeight(root) != -1;
        }
        
        private static int checkHeight(TreeNode root) {
            if (root == null) return 0;
            
            int leftHeight = root.children.isEmpty() ? 0 : checkHeight(root.children.get(0));
            if (leftHeight == -1) return -1;
            
            int rightHeight = root.children.size() > 1 ? checkHeight(root.children.get(1)) : 0;
            if (rightHeight == -1) return -1;
            
            if (Math.abs(leftHeight - rightHeight) > 1) return -1;
            return 1 + Math.max(leftHeight, rightHeight);
        }
    }
    
    // Common DFS/BFS problems
    public static boolean hasPath(int[][] graph, int start, int end) {
        if (graph.length == 0 || start < 0 || start >= graph.length
                || end < 0 || end >= graph.length) return false;
        boolean[] visited = new boolean[graph.length];
        return dfsPath(graph, start, end, visited);
    }

    private static boolean dfsPath(int[][] graph, int current, int end, boolean[] visited) {
        if (current == end) return true;
        visited[current] = true;
        for (int neighbor : graph[current]) {
            if (!visited[neighbor] && dfsPath(graph, neighbor, end, visited)) return true;
        }
        return false;
    }

    public static List<List<Integer>> allPathsSourceTarget(int[][] graph) {
        List<List<Integer>> result = new ArrayList<>();
        if (graph.length == 0) return result;
        List<Integer> path = new ArrayList<>();
        boolean[] onPath = new boolean[graph.length];
        dfsAllPaths(graph, 0, graph.length - 1, path, onPath, result);
        return result;
    }

    private static void dfsAllPaths(int[][] graph, int node, int target, List<Integer> path,
                                    boolean[] onPath, List<List<Integer>> result) {
        path.add(node);
        onPath[node] = true;
        if (node == target) {
            result.add(new ArrayList<>(path));
        } else {
            for (int neighbor : graph[node]) {
                if (!onPath[neighbor]) {
                    dfsAllPaths(graph, neighbor, target, path, onPath, result);
                }
            }
        }
        onPath[node] = false;
        path.remove(path.size() - 1);
    }

    public static int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (n == 0) return -1;
        for (int[] row : grid) {
            if (row == null || row.length != n) return -1;
        }
        if (grid[0][0] != 0 || grid[n - 1][n - 1] != 0) return -1;
        int[][] dirs = {{0,1},{1,0},{0,-1},{-1,0},{1,1},{-1,-1},{1,-1},{-1,1}};
        Queue<int[]> queue = new LinkedList<>();
        queue.offer(new int[]{0,0,1});
        grid[0][0] = 1;
        while (!queue.isEmpty()) {
            int[] curr = queue.poll();
            int r = curr[0], c = curr[1], d = curr[2];
            if (r == n - 1 && c == n - 1) return d;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                    queue.offer(new int[]{nr, nc, d + 1});
                    grid[nr][nc] = 1;
                }
            }
        }
        return -1;
    }

    public static boolean canFinish(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] pre : prerequisites) graph.get(pre[1]).add(pre[0]);
        int[] state = new int[numCourses];
        for (int i = 0; i < numCourses; i++) {
            if (hasCycle(graph, i, state)) return false;
        }
        return true;
    }

    private static boolean hasCycle(List<List<Integer>> graph, int node, int[] state) {
        if (state[node] == 1) return true;
        if (state[node] == 2) return false;
        state[node] = 1;
        for (int neighbor : graph.get(node)) {
            if (hasCycle(graph, neighbor, state)) return true;
        }
        state[node] = 2;
        return false;
    }

    public static int[] findOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        int[] indegree = new int[numCourses];
        for (int[] pre : prerequisites) {
            graph.get(pre[1]).add(pre[0]);
            indegree[pre[0]]++;
        }
        Queue<Integer> queue = new LinkedList<>();
        for (int i = 0; i < numCourses; i++) if (indegree[i] == 0) queue.offer(i);
        int[] order = new int[numCourses];
        int idx = 0;
        while (!queue.isEmpty()) {
            int node = queue.poll();
            order[idx++] = node;
            for (int neighbor : graph.get(node)) {
                indegree[neighbor]--;
                if (indegree[neighbor] == 0) queue.offer(neighbor);
            }
        }
        return idx == numCourses ? order : new int[0];
    }

    private static void check(boolean cond, String msg) {
        if (!cond) throw new AssertionError(msg);
    }

    private static String captureOutput(Runnable action) {
        PrintStream originalOut = System.out;
        ByteArrayOutputStream output = new ByteArrayOutputStream();
        try {
            System.setOut(new PrintStream(output));
            action.run();
        } finally {
            System.setOut(originalOut);
        }
        return output.toString().trim();
    }
    
    public static void main(String[] args) {
        Graph emptyGraph = new Graph(0);
        check(!emptyGraph.isConnected(), "empty graph should not be connected");
        check(emptyGraph.countConnectedComponents() == 0, "empty graph has no components");

        Graph singleGraph = new Graph(1);
        check(singleGraph.isConnected(), "single-vertex graph should be connected");
        check(singleGraph.countConnectedComponents() == 1, "single-vertex graph has one component");

        // Test graph operations
        Graph g = new Graph(6);
        g.addEdge(0, 1);
        g.addEdge(0, 2);
        g.addEdge(1, 3);
        g.addEdge(2, 4);
        g.addEdge(3, 5);

        boolean[] recursiveVisited = new boolean[6];
        check(captureOutput(() -> g.dfsRecursive(0, recursiveVisited))
                        .equals("0 1 3 5 2 4"),
                "recursive DFS traversal order mismatch");
        for (boolean wasVisited : recursiveVisited) {
            check(wasVisited, "recursive DFS should visit every reachable vertex");
        }
        check(captureOutput(() -> g.dfsIterative(0)).equals("0 2 4 1 3 5"),
                "iterative DFS traversal order mismatch");
        check(captureOutput(() -> g.bfs(0)).equals("0 1 2 3 4 5"),
                "BFS traversal order mismatch");
        check(g.isConnected(), "sample graph should be connected");
        check(g.countConnectedComponents() == 1, "sample graph should have one component");

        Graph disconnectedGraph = new Graph(5);
        disconnectedGraph.addEdge(0, 1);
        disconnectedGraph.addEdge(0, 1);
        disconnectedGraph.addEdge(3, 4);
        check(!disconnectedGraph.isConnected(), "disconnected graph should not be connected");
        check(disconnectedGraph.countConnectedComponents() == 3,
                "duplicate edges should not affect component count");

        int[][] pathsGraph = {{1, 1, 2}, {3}, {3}, {}};
        check(hasPath(pathsGraph, 0, 3), "path should be found despite duplicate edges");
        check(!hasPath(pathsGraph, 3, 0), "missing directed path should not be found");
        check(!hasPath(new int[0][], 0, 0), "empty graph should have no path");
        check(!hasPath(pathsGraph, -1, 3), "out-of-range start should not have a path");
        check(allPathsSourceTarget(pathsGraph).equals(Arrays.asList(
                Arrays.asList(0, 1, 3), Arrays.asList(0, 1, 3), Arrays.asList(0, 2, 3))),
                "all paths should preserve duplicate edges");
        check(allPathsSourceTarget(new int[0][]).isEmpty(), "empty graph should have no paths");
        check(allPathsSourceTarget(new int[][]{{}}).equals(
                Arrays.asList(Arrays.asList(0))), "single-node graph should have one path");
        check(allPathsSourceTarget(new int[][]{{1}, {0, 2}, {}}).equals(
                Arrays.asList(Arrays.asList(0, 1, 2))),
                "all paths should terminate on cyclic graphs without repeating vertices");

        check(shortestPathBinaryMatrix(new int[][]{
                {0, 1, 1}, {1, 1, 0}, {1, 0, 0}}) == -1,
                "blocked binary matrix path should be unreachable");
        check(shortestPathBinaryMatrix(new int[][]{{0, 0}, {1, 0}}) == 2,
                "binary matrix should use a diagonal shortest path");
        check(shortestPathBinaryMatrix(new int[][]{{0}}) == 1,
                "single open cell should have path length one");
        check(shortestPathBinaryMatrix(new int[][]{{1}}) == -1,
                "single blocked cell should be unreachable");
        check(shortestPathBinaryMatrix(new int[0][0]) == -1,
                "empty binary matrix should be unreachable");
        check(shortestPathBinaryMatrix(new int[][]{{0, 0}, {0}}) == -1,
                "non-square binary matrix should be rejected");
        check(shortestPathBinaryMatrix(new int[][]{{0}, {0, 0}}) == -1,
                "non-square binary matrix should be rejected in any row");

        check(canFinish(2, new int[][]{{1, 0}}), "acyclic prerequisites should be finishable");
        check(!canFinish(2, new int[][]{{1, 0}, {0, 1}}),
                "cyclic prerequisites should not be finishable");
        check(canFinish(0, new int[0][2]), "zero courses should be finishable");
        check(Arrays.equals(findOrder(2, new int[][]{{1, 0}}), new int[]{0, 1}),
                "course order should respect prerequisites");
        check(findOrder(2, new int[][]{{1, 0}, {0, 1}}).length == 0,
                "cyclic prerequisites should have no course order");
        check(findOrder(0, new int[0][2]).length == 0, "zero courses should have an empty order");
        
        System.out.print("DFS (recursive): ");
        boolean[] visited = new boolean[6];
        g.dfsRecursive(0, visited);
        System.out.println();
        
        System.out.print("DFS (iterative): ");
        g.dfsIterative(0);
        System.out.println();
        
        System.out.print("BFS: ");
        g.bfs(0);
        System.out.println();
        
        System.out.println("Connected components: " + g.countConnectedComponents());
        
        // Test tree operations
        TreeNode root = new TreeNode(1);
        root.children.add(new TreeNode(2));
        root.children.add(new TreeNode(3));
        root.children.get(0).children.add(new TreeNode(4));
        root.children.get(0).children.add(new TreeNode(5));

        check(TreeTraversal.preorderTraversal(root).equals(
                Arrays.asList(1, 2, 4, 5, 3)), "preorder traversal mismatch");
        check(TreeTraversal.inorderTraversal(root).equals(
                Arrays.asList(4, 2, 5, 1, 3)), "inorder traversal mismatch");
        check(TreeTraversal.postorderTraversal(root).equals(
                Arrays.asList(4, 5, 2, 3, 1)), "postorder traversal mismatch");
        check(TreeTraversal.levelOrder(root).equals(Arrays.asList(
                Arrays.asList(1), Arrays.asList(2, 3), Arrays.asList(4, 5))),
                "level-order traversal mismatch");
        check(TreeTraversal.maxDepth(root) == 3, "tree depth mismatch");
        check(TreeTraversal.isBalanced(root), "sample tree should be balanced");

        TreeNode negativeDuplicateTree = new TreeNode(-1);
        negativeDuplicateTree.children.add(new TreeNode(-1));
        check(TreeTraversal.preorderTraversal(negativeDuplicateTree).equals(
                Arrays.asList(-1, -1)), "traversal should preserve negative duplicate values");
        check(TreeTraversal.maxDepth(negativeDuplicateTree) == 2,
                "single-branch tree depth mismatch");
        check(TreeTraversal.preorderTraversal(null).isEmpty(), "null tree preorder should be empty");
        check(TreeTraversal.inorderTraversal(null).isEmpty(), "null tree inorder should be empty");
        check(TreeTraversal.postorderTraversal(null).isEmpty(), "null tree postorder should be empty");
        check(TreeTraversal.levelOrder(null).isEmpty(), "null tree level order should be empty");
        check(TreeTraversal.maxDepth(null) == 0, "null tree depth should be zero");
        check(TreeTraversal.isBalanced(null), "null tree should be balanced");
        
        System.out.println("Tree height: " + TreeTraversal.maxDepth(root));
        System.out.println("Is balanced: " + TreeTraversal.isBalanced(root));
    }
}
