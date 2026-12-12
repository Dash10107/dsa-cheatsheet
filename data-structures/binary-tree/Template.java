import java.util.*;

public class Template {
    static class TreeNode {
        int val;
        TreeNode left;
        TreeNode right;
        
        TreeNode(int x) {
            val = x;
        }
    }
    
    static class BinaryTree {
        private TreeNode root;
        
        public BinaryTree() {
            root = null;
        }
        
        public void insert(int val) {
            root = insertHelper(root, val);
        }
        
        private TreeNode insertHelper(TreeNode node, int val) {
            if (node == null) return new TreeNode(val);
            if (val < node.val) {
                node.left = insertHelper(node.left, val);
            } else {
                node.right = insertHelper(node.right, val);
            }
            return node;
        }
        
        // DFS Traversals
        public List<Integer> preorderTraversal() {
            List<Integer> result = new ArrayList<>();
            preorderHelper(root, result);
            return result;
        }
        
        private void preorderHelper(TreeNode node, List<Integer> result) {
            if (node == null) return;
            result.add(node.val);
            preorderHelper(node.left, result);
            preorderHelper(node.right, result);
        }
        
        public List<Integer> inorderTraversal() {
            List<Integer> result = new ArrayList<>();
            inorderHelper(root, result);
            return result;
        }
        
        private void inorderHelper(TreeNode node, List<Integer> result) {
            if (node == null) return;
            inorderHelper(node.left, result);
            result.add(node.val);
            inorderHelper(node.right, result);
        }
        
        public List<Integer> postorderTraversal() {
            List<Integer> result = new ArrayList<>();
            postorderHelper(root, result);
            return result;
        }
        
        private void postorderHelper(TreeNode node, List<Integer> result) {
            if (node == null) return;
            postorderHelper(node.left, result);
            postorderHelper(node.right, result);
            result.add(node.val);
        }
        
        // BFS Traversal
        public List<List<Integer>> levelOrderTraversal() {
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
                    
                    if (node.left != null) queue.offer(node.left);
                    if (node.right != null) queue.offer(node.right);
                }
                result.add(level);
            }
            return result;
        }
        
        public int maxDepth() {
            return maxDepthHelper(root);
        }
        
        private int maxDepthHelper(TreeNode node) {
            if (node == null) return 0;
            return 1 + Math.max(maxDepthHelper(node.left), maxDepthHelper(node.right));
        }
        
        public boolean isBalanced() {
            return isBalancedHelper(root) != -1;
        }
        
        private int isBalancedHelper(TreeNode node) {
            if (node == null) return 0;
            
            int left = isBalancedHelper(node.left);
            if (left == -1) return -1;
            
            int right = isBalancedHelper(node.right);
            if (right == -1) return -1;
            
            if (Math.abs(left - right) > 1) return -1;
            return 1 + Math.max(left, right);
        }
    }
    
    // Common tree operations
    public static boolean isSameTree(TreeNode p, TreeNode q) {
    if (p == null && q == null) return true;
    if (p == null || q == null) return false;
    if (p.val != q.val) return false;
    return isSameTree(p.left, q.left) && isSameTree(p.right, q.right);
    }
    
    public static boolean isSymmetric(TreeNode root) {
        if (root == null) return true;
        return isMirror(root.left, root.right);
    }
    private static boolean isMirror(TreeNode left, TreeNode right) {
        if (left == null && right == null) return true;
        if (left == null || right == null) return false;
        if (left.val != right.val) return false;
        return isMirror(left.left, right.right) && isMirror(left.right, right.left);
    }
    
    public static TreeNode invertTree(TreeNode root) {
    if (root == null) return null;
    TreeNode left = invertTree(root.left);
    TreeNode right = invertTree(root.right);
    root.left = right;
    root.right = left;
    return root;
    }
    
    private static void check(boolean cond, String msg) {
        if (!cond) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        BinaryTree tree = new BinaryTree();
        tree.insert(5);
        tree.insert(3);
        tree.insert(7);
        tree.insert(1);
        tree.insert(9);

        check(tree.preorderTraversal().equals(Arrays.asList(5, 3, 1, 7, 9)), "preorder traversal");
        check(tree.inorderTraversal().equals(Arrays.asList(1, 3, 5, 7, 9)), "inorder traversal");
        check(tree.postorderTraversal().equals(Arrays.asList(1, 3, 9, 7, 5)), "postorder traversal");
        check(tree.levelOrderTraversal().equals(Arrays.asList(
            Arrays.asList(5), Arrays.asList(3, 7), Arrays.asList(1, 9)
        )), "level-order traversal");
        check(tree.maxDepth() == 3, "sample max depth");
        check(tree.isBalanced(), "sample tree is balanced");

        BinaryTree empty = new BinaryTree();
        check(empty.preorderTraversal().isEmpty(), "empty preorder traversal");
        check(empty.inorderTraversal().isEmpty(), "empty inorder traversal");
        check(empty.postorderTraversal().isEmpty(), "empty postorder traversal");
        check(empty.levelOrderTraversal().isEmpty(), "empty level-order traversal");
        check(empty.maxDepth() == 0, "empty tree depth");
        check(empty.isBalanced(), "empty tree is balanced");

        BinaryTree single = new BinaryTree();
        single.insert(-7);
        check(single.inorderTraversal().equals(Collections.singletonList(-7)), "negative single value");
        check(single.maxDepth() == 1 && single.isBalanced(), "single-node tree");

        BinaryTree duplicates = new BinaryTree();
        duplicates.insert(0);
        duplicates.insert(0);
        duplicates.insert(-1);
        check(duplicates.inorderTraversal().equals(Arrays.asList(-1, 0, 0)), "duplicates and negative values");

        BinaryTree oneSided = new BinaryTree();
        oneSided.insert(2);
        oneSided.insert(1);
        oneSided.insert(0);
        check(oneSided.levelOrderTraversal().equals(Arrays.asList(
            Arrays.asList(2), Arrays.asList(1), Arrays.asList(0)
        )), "missing right children");
        check(oneSided.maxDepth() == 3 && !oneSided.isBalanced(), "one-sided tree depth and balance");

        check(isSameTree(null, null), "two empty trees are the same");
        check(!isSameTree(new TreeNode(1), null), "a missing tree is not the same as a node");
        check(isSymmetric(null), "empty tree is symmetric");
        check(invertTree(null) == null, "inverting an empty tree");

        System.out.println("Inorder: " + tree.inorderTraversal());
        System.out.println("Max depth: " + tree.maxDepth());
        System.out.println("Is balanced: " + tree.isBalanced());
    }
}
