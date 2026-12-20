import java.util.*;

public class Template {
    // Prefix trie supporting duplicate words and deletion.
    static class Trie {
        private static class Node {
            Map<Character, Node> children = new HashMap<>();
            int prefixCount, wordCount;
        }

        private final Node root = new Node();

        public void insert(String word) {
            Node node = root;
            node.prefixCount++;
            for (char c : word.toCharArray()) {
                node = node.children.computeIfAbsent(c, key -> new Node());
                node.prefixCount++;
            }
            node.wordCount++;
        }

        private Node walk(String word) {
            Node node = root;
            for (char c : word.toCharArray()) {
                node = node.children.get(c);
                if (node == null) return null;
            }
            return node;
        }

        public int countWordsEqualTo(String word) {
            Node node = walk(word);
            return node == null ? 0 : node.wordCount;
        }

        public int countWordsStartingWith(String prefix) {
            Node node = walk(prefix);
            return node == null ? 0 : node.prefixCount;
        }

        public boolean search(String word) { return countWordsEqualTo(word) > 0; }
        public boolean startsWith(String prefix) { return countWordsStartingWith(prefix) > 0; }

        public boolean erase(String word) {
            if (!search(word)) return false;
            Node node = root;
            node.prefixCount--;
            for (char c : word.toCharArray()) {
                node = node.children.get(c);
                node.prefixCount--;
            }
            node.wordCount--;
            return true;
        }
    }

    // Values and queries must fit in the selected nonnegative bit width.
    static class BinaryXorTrie {
        private static class Node {
            Node[] children = new Node[2];
            int count;
        }

        private final Node root = new Node();
        private final int maxBit;

        public BinaryXorTrie() { this(30); }

        public BinaryXorTrie(int maxBit) {
            if (maxBit < 0 || maxBit > 30) throw new IllegalArgumentException("maxBit must be between 0 and 30");
            this.maxBit = maxBit;
        }

        public int size() { return root.count; }

        public void insert(int value) {
            Node node = root;
            node.count++;
            for (int bit = maxBit; bit >= 0; bit--) {
                int b = (value >>> bit) & 1;
                if (node.children[b] == null) node.children[b] = new Node();
                node = node.children[b];
                node.count++;
            }
        }

        // The caller must ensure that value is present.
        public void remove(int value) {
            Node node = root;
            node.count--;
            for (int bit = maxBit; bit >= 0; bit--) {
                node = node.children[(value >>> bit) & 1];
                node.count--;
            }
        }

        private int xor(int value, boolean maximize) {
            if (root.count == 0) throw new NoSuchElementException("BinaryXorTrie is empty");
            Node node = root;
            int result = 0;
            for (int bit = maxBit; bit >= 0; bit--) {
                int b = (value >>> bit) & 1;
                int preferred = maximize ? b ^ 1 : b;
                if (node.children[preferred] == null || node.children[preferred].count == 0) preferred ^= 1;
                if (preferred != b) result |= 1 << bit;
                node = node.children[preferred];
            }
            return result;
        }

        public int maxXor(int value) { return xor(value, true); }
        public int minXor(int value) { return xor(value, false); }

        public int countXorLessThan(int value, long limit) {
            if (limit <= 0) return 0;
            if (limit >= (1L << (maxBit + 1))) return root.count;
            Node node = root;
            int total = 0;
            for (int bit = maxBit; bit >= 0 && node != null; bit--) {
                int b = (value >>> bit) & 1;
                if (((limit >>> bit) & 1) != 0) {
                    if (node.children[b] != null) total += node.children[b].count;
                    node = node.children[b ^ 1];
                } else {
                    node = node.children[b];
                }
            }
            return total;
        }
    }

    public static void main(String[] args) {
        Trie trie = new Trie();
        trie.insert("app");
        trie.insert("apple");
        if (!trie.search("app") || trie.countWordsStartingWith("app") != 2 || !trie.erase("app")) {
            throw new AssertionError("prefix trie");
        }
        BinaryXorTrie xor = new BinaryXorTrie(5);
        xor.insert(5);
        xor.insert(25);
        if (xor.maxXor(5) != 28) throw new AssertionError("xor trie");
        xor.remove(25);
        if (xor.maxXor(5) != 0) throw new AssertionError("xor deletion");
        System.out.println("Trie & BinaryXorTrie smoke test passed.");
    }
}
