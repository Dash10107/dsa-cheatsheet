"""
Trie (Prefix Tree) and Binary XOR Trie templates.

Includes:
- `Trie`: insert, search, starts_with, count_words_equal_to, count_words_starting_with, erase
- `BinaryXorTrie`: insert, remove (lazy count-based deletion), max_xor, min_xor, count_xor_less_than
"""

from __future__ import annotations


class _TrieNode:
    __slots__ = ("children", "prefix_count", "word_count")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.prefix_count: int = 0
        self.word_count: int = 0


class Trie:
    """Prefix tree supporting multiplicity counts and word deletion."""

    def __init__(self) -> None:
        self.root = _TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        node.prefix_count += 1
        for ch in word:
            nxt = node.children.get(ch)
            if nxt is None:
                nxt = _TrieNode()
                node.children[ch] = nxt
            node = nxt
            node.prefix_count += 1
        node.word_count += 1

    def _walk(self, s: str) -> _TrieNode | None:
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.word_count > 0

    def starts_with(self, prefix: str) -> bool:
        node = self._walk(prefix)
        return node is not None and node.prefix_count > 0

    def count_words_equal_to(self, word: str) -> int:
        node = self._walk(word)
        return node.word_count if node is not None else 0

    def count_words_starting_with(self, prefix: str) -> int:
        node = self._walk(prefix)
        return node.prefix_count if node is not None else 0

    def erase(self, word: str) -> bool:
        """Remove one occurrence of `word`. Returns True if removed."""
        if not self.search(word):
            return False
        node = self.root
        node.prefix_count -= 1
        for ch in word:
            nxt = node.children[ch]
            nxt.prefix_count -= 1
            if nxt.prefix_count == 0:
                del node.children[ch]
                return True
            node = nxt
        node.word_count -= 1
        return True


class BinaryXorTrie:
    """
    Flat-array Binary XOR Trie with O(B) insert, lazy deletion, max/min XOR,
    and count of elements `y` satisfying `(x ^ y) < limit`.
    """

    def __init__(self, max_bit: int = 30) -> None:
        self.max_bit = max_bit
        self.ch0: list[int] = [-1]
        self.ch1: list[int] = [-1]
        self.cnt: list[int] = [0]

    def __len__(self) -> int:
        return self.cnt[0]

    def _new_node(self) -> int:
        self.ch0.append(-1)
        self.ch1.append(-1)
        self.cnt.append(0)
        return len(self.cnt) - 1

    def insert(self, val: int) -> None:
        node = 0
        self.cnt[node] += 1
        for bit in range(self.max_bit, -1, -1):
            if (val >> bit) & 1:
                nxt = self.ch1[node]
                if nxt == -1:
                    nxt = self._new_node()
                    self.ch1[node] = nxt
            else:
                nxt = self.ch0[node]
                if nxt == -1:
                    nxt = self._new_node()
                    self.ch0[node] = nxt
            node = nxt
            self.cnt[node] += 1

    def remove(self, val: int) -> None:
        """Remove one copy of `val` (caller guarantees `val` is present)."""
        node = 0
        self.cnt[node] -= 1
        for bit in range(self.max_bit, -1, -1):
            node = self.ch1[node] if ((val >> bit) & 1) else self.ch0[node]
            self.cnt[node] -= 1

    def max_xor(self, val: int) -> int:
        """Return max(val ^ y) over all y currently in the trie."""
        if self.cnt[0] == 0:
            raise ValueError("BinaryXorTrie is empty")
        node = 0
        ans = 0
        for bit in range(self.max_bit, -1, -1):
            b = (val >> bit) & 1
            want = self.ch0[node] if b else self.ch1[node]
            if want != -1 and self.cnt[want] > 0:
                ans |= 1 << bit
                node = want
            else:
                node = self.ch1[node] if b else self.ch0[node]
        return ans

    def min_xor(self, val: int) -> int:
        """Return min(val ^ y) over all y currently in the trie."""
        if self.cnt[0] == 0:
            raise ValueError("BinaryXorTrie is empty")
        node = 0
        ans = 0
        for bit in range(self.max_bit, -1, -1):
            b = (val >> bit) & 1
            same = self.ch1[node] if b else self.ch0[node]
            if same != -1 and self.cnt[same] > 0:
                node = same
            else:
                ans |= 1 << bit
                node = self.ch0[node] if b else self.ch1[node]
        return ans

    def count_xor_less_than(self, val: int, limit: int) -> int:
        """Count elements y in the trie such that (val ^ y) < limit."""
        if limit <= 0 or self.cnt[0] == 0:
            return 0
        node = 0
        total = 0
        for bit in range(self.max_bit, -1, -1):
            if node == -1 or self.cnt[node] == 0:
                break
            vb = (val >> bit) & 1
            lb = (limit >> bit) & 1
            same = self.ch1[node] if vb else self.ch0[node]
            diff = self.ch0[node] if vb else self.ch1[node]
            if lb == 1:
                if same != -1:
                    total += self.cnt[same]
                node = diff
            else:
                node = same
        return total


if __name__ == "__main__":
    trie = Trie()
    for w in ("apple", "app", "apply"):
        trie.insert(w)
    assert trie.search("app")
    assert trie.count_words_starting_with("app") == 3
    trie.erase("app")
    assert not trie.search("app")

    xt = BinaryXorTrie(max_bit=20)
    for x in (3, 10, 5, 25, 2, 8):
        xt.insert(x)
    assert xt.max_xor(5) == 28  # 5 ^ 25 = 28
    xt.remove(25)
    assert xt.max_xor(5) == 15  # 5 ^ 10 = 15
    print("Trie & BinaryXorTrie smoke test passed.")
