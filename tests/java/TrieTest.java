import java.util.*;

public class TrieTest {
    private static void check(boolean value) {
        if (!value) throw new AssertionError();
    }

    public static void main(String[] args) {
        Template.Trie trie = new Template.Trie();
        trie.insert("");
        trie.insert("app");
        trie.insert("app");
        trie.insert("apple");
        check(trie.search("") && trie.countWordsStartingWith("") == 4);
        check(trie.countWordsEqualTo("app") == 2 && trie.startsWith("ap"));
        check(trie.erase("app") && trie.search("app"));
        check(trie.erase("app") && !trie.search("app") && trie.startsWith("app"));
        check(!trie.erase("app") && trie.erase("") && !trie.search(""));

        Template.BinaryXorTrie oneBit = new Template.BinaryXorTrie(0);
        oneBit.insert(0);
        oneBit.insert(1);
        check(oneBit.maxXor(0) == 1 && oneBit.minXor(1) == 0);
        check(oneBit.countXorLessThan(0, 1) == 1 && oneBit.countXorLessThan(0, 2) == 2);
        Template.BinaryXorTrie widest = new Template.BinaryXorTrie(30);
        widest.insert(0);
        widest.insert(Integer.MAX_VALUE);
        check(widest.maxXor(0) == Integer.MAX_VALUE && widest.minXor(Integer.MAX_VALUE) == 0);
        check(widest.countXorLessThan(0, Integer.MAX_VALUE) == 1);
        check(widest.countXorLessThan(0, 1L << 31) == 2);

        Template.BinaryXorTrie xor = new Template.BinaryXorTrie(5);
        List<Integer> values = new ArrayList<>();
        Random random = new Random(42);
        for (int i = 0; i < 400; i++) {
            if (values.isEmpty() || random.nextBoolean()) {
                int value = random.nextInt(64);
                values.add(value);
                xor.insert(value);
            } else {
                int index = random.nextInt(values.size());
                xor.remove(values.remove(index));
            }
            int x = random.nextInt(64);
            int limit = random.nextInt(66);
            int count = 0, min = Integer.MAX_VALUE, max = 0;
            for (int value : values) {
                int result = x ^ value;
                if (result < limit) count++;
                min = Math.min(min, result);
                max = Math.max(max, result);
            }
            check(xor.size() == values.size());
            check(xor.countXorLessThan(x, limit) == count);
            if (!values.isEmpty()) check(xor.minXor(x) == min && xor.maxXor(x) == max);
        }
    }
}
