import java.util.*;

/**
 * Aho-Corasick automaton: O(|T| + sum |P_i|) multi-pattern matching and occurrence counting.
 * Propagates visit counts in reverse BFS order along failure links so overlapping patterns stay linear.
 * Operates on UTF-16 code units (char): out-of-range characters are rejected in patterns and treated
 * as separators (resetting state to root) in text.
 */
public class AhoCorasick {
    private static class Node {
        final int[] next;
        int fail = 0;

        Node(int alpha) {
            this.next = new int[alpha];
            Arrays.fill(this.next, -1);
        }
    }

    private final int alpha;
    private final int base;
    private final List<Node> nodes = new ArrayList<>();
    private final List<Integer> order = new ArrayList<>();
    private final List<Integer> patternNode = new ArrayList<>();
    private boolean built = false;

    public AhoCorasick() {
        this(26, 'a');
    }

    public AhoCorasick(int alpha, char base) {
        if (alpha <= 0) {
            throw new IllegalArgumentException("alphabet size must be positive");
        }
        this.alpha = alpha;
        this.base = base;
        this.nodes.add(new Node(alpha));
    }

    /** Inserts `pattern` before `build()` and returns its 0-based ID (handles duplicates cleanly). */
    public int addPattern(String pattern) {
        if (built) {
            throw new IllegalStateException("Cannot add patterns after build()");
        }
        if (pattern.isEmpty()) {
            throw new IllegalArgumentException("empty pattern is not allowed");
        }
        for (int i = 0; i < pattern.length(); i++) {
            int c = pattern.charAt(i) - base;
            if (c < 0 || c >= alpha) {
                throw new IllegalArgumentException("character out of configured alphabet range");
            }
        }
        int u = 0;
        for (int i = 0; i < pattern.length(); i++) {
            int c = pattern.charAt(i) - base;
            if (nodes.get(u).next[c] == -1) {
                nodes.get(u).next[c] = nodes.size();
                nodes.add(new Node(alpha));
            }
            u = nodes.get(u).next[c];
        }
        int id = patternNode.size();
        patternNode.add(u);
        return id;
    }

    /** Computes failure links and completes automaton transitions via BFS. */
    public void build() {
        if (built) return;
        order.clear();
        ArrayDeque<Integer> q = new ArrayDeque<>();
        Node root = nodes.get(0);
        for (int c = 0; c < alpha; c++) {
            int v = root.next[c];
            if (v != -1) {
                nodes.get(v).fail = 0;
                q.add(v);
                order.add(v);
            } else {
                root.next[c] = 0;
            }
        }
        while (!q.isEmpty()) {
            int u = q.poll();
            int failU = nodes.get(u).fail;
            Node uNode = nodes.get(u);
            Node failUNode = nodes.get(failU);
            for (int c = 0; c < alpha; c++) {
                int v = uNode.next[c];
                if (v != -1) {
                    nodes.get(v).fail = failUNode.next[c];
                    q.add(v);
                    order.add(v);
                } else {
                    uNode.next[c] = failUNode.next[c];
                }
            }
        }
        built = true;
    }

    /** Returns occurrence counts (including overlaps) for every added pattern ID. */
    public long[] countOccurrences(String text) {
        if (!built) build();
        long[] hits = new long[nodes.size()];
        hits[0] = 1;
        int u = 0;
        for (int i = 0; i < text.length(); i++) {
            int c = text.charAt(i) - base;
            if (c < 0 || c >= alpha) {
                u = 0;
                continue;
            }
            u = nodes.get(u).next[c];
            hits[u]++;
        }
        for (int i = order.size() - 1; i >= 0; i--) {
            int v = order.get(i);
            hits[nodes.get(v).fail] += hits[v];
        }
        long[] counts = new long[patternNode.size()];
        for (int i = 0; i < patternNode.size(); i++) {
            counts[i] = hits[patternNode.get(i)];
        }
        return counts;
    }

    /** Returns whether each added pattern occurs at least once in `text`. */
    public boolean[] findPresent(String text) {
        long[] counts = countOccurrences(text);
        boolean[] present = new boolean[counts.length];
        for (int i = 0; i < counts.length; i++) {
            present[i] = counts[i] > 0;
        }
        return present;
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError("AhoCorasick self-test failed: " + message);
        }
    }

    public static void main(String[] args) {
        // Test 1: Overlapping and duplicate patterns (matches C++ and Python smoke tests)
        AhoCorasick ac = new AhoCorasick();
        for (String p : new String[]{"he", "she", "hers", "his", "he"}) {
            ac.addPattern(p);
        }
        ac.build();
        check(
            Arrays.equals(ac.countOccurrences("ushers"), new long[]{1, 1, 1, 0, 1}),
            "countOccurrences mismatch for 'ushers'"
        );
        check(
            Arrays.equals(ac.findPresent("ushers"), new boolean[]{true, true, true, false, true}),
            "findPresent mismatch for 'ushers'"
        );

        // Test 2: Full byte alphabet [0..255]
        AhoCorasick byteAc = new AhoCorasick(256, '\0');
        byteAc.addPattern("\u0080\u00ff");
        byteAc.addPattern("\u00ff");
        byteAc.build();
        check(
            Arrays.equals(byteAc.countOccurrences("a\u0080\u00ff\u00ff"), new long[]{1, 2}),
            "byte alphabet countOccurrences mismatch"
        );

        // Test 3: Out-of-range character rejection and reset on unseen characters
        AhoCorasick rangeAc = new AhoCorasick();
        boolean threwOutOfRange = false;
        try {
            rangeAc.addPattern("A");
        } catch (IllegalArgumentException e) {
            threwOutOfRange = true;
        }
        check(threwOutOfRange, "expected IllegalArgumentException for 'A'");
        rangeAc.addPattern("ab");
        rangeAc.build();
        check(
            Arrays.equals(rangeAc.countOccurrences("abAab"), new long[]{2}),
            "countOccurrences mismatch for 'abAab'"
        );
        // Verify out-of-range character resets state (skipping 'A' would wrongly match "ab")
        check(
            Arrays.equals(rangeAc.countOccurrences("aAb"), new long[]{0}),
            "out-of-range character must reset state: expected 0 for 'aAb'"
        );

        // Test 4: Overlap-heavy count propagation
        AhoCorasick overlap = new AhoCorasick();
        overlap.addPattern("a");
        overlap.addPattern("aa");
        overlap.addPattern("aaa");
        check(
            Arrays.equals(overlap.countOccurrences("aaaa"), new long[]{4, 3, 2}),
            "overlap countOccurrences mismatch for 'aaaa'"
        );

        // Test 5: Empty text returns all zeros
        check(
            Arrays.equals(overlap.countOccurrences(""), new long[]{0, 0, 0}),
            "empty text should return all zeros"
        );

        // Test 6: Empty pattern and addPattern after build() throw expected exceptions
        boolean threwEmpty = false;
        try {
            new AhoCorasick().addPattern("");
        } catch (IllegalArgumentException e) {
            threwEmpty = true;
        }
        check(threwEmpty, "expected IllegalArgumentException for empty pattern");

        boolean threwAfterBuild = false;
        try {
            overlap.addPattern("b");
        } catch (IllegalStateException e) {
            threwAfterBuild = true;
        }
        check(threwAfterBuild, "expected IllegalStateException when adding after build()");

        // Test 7: Full UTF-16 code units do not alias byte-range chars & base > U+00FF works
        AhoCorasick unicodeAc = new AhoCorasick();
        unicodeAc.addPattern("a");
        unicodeAc.build();
        check(
            Arrays.equals(unicodeAc.countOccurrences("\u0161"), new long[]{0}),
            "Unicode char \\u0161 must not alias 'a'"
        );
        boolean threwUnicode = false;
        try {
            new AhoCorasick().addPattern("\u0161");
        } catch (IllegalArgumentException e) {
            threwUnicode = true;
        }
        check(threwUnicode, "expected IllegalArgumentException for \\u0161");

        AhoCorasick highBaseAc = new AhoCorasick(2, '\u0100');
        highBaseAc.addPattern("\u0100");
        highBaseAc.build();
        check(
            Arrays.equals(highBaseAc.countOccurrences("\u0000"), new long[]{0}),
            "char \\u0000 must not alias base \\u0100"
        );
        check(
            Arrays.equals(highBaseAc.countOccurrences("\u0100"), new long[]{1}),
            "expected 1 match for base \\u0100"
        );

        System.out.println("AhoCorasick Java self-test passed.");
    }
}