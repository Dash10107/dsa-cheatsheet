# Data Structures Templates (Python, C++20, Java)

> **Insert any template in 1 second:** Install [**DSA Templates** for VS Code](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) (`ext install dash10107.dsa-templates`), or install the zero-dependency CLI (`pip install dsa-templates` · `npx dsa-templates setup`). Browse the full searchable handbook at **[dash10107.github.io/dsa-cheatsheet](https://dash10107.github.io/dsa-cheatsheet/)**.

## Core Data Structures (Interviews & Fundamentals)

| Topic | Key Operations & Use Cases | Templates |
| :--- | :--- | :--- |
| [Arrays](./arrays/) | Random access, Kadane's, difference arrays, in-place transforms | [Py](./arrays/template.py) · [C++](./arrays/template.cpp) · [Java](./arrays/Template.java) |
| [Strings](./strings/) | Frequency maps, palindromes, sliding character windows | [Py](./strings/template.py) · [C++](./strings/template.cpp) · [Java](./strings/Template.java) |
| [HashMap](./hashmap/) | $O(1)$ average lookup, counting, prefix maps | [Py](./hashmap/template.py) · [C++](./hashmap/template.cpp) · [Java](./hashmap/Template.java) |
| [Linked List](./linked-list/) | Dummy head, Floyd's cycle detection, in-place reversal, LRU/LFU | [Py](./linked-list/template.py) · [C++](./linked-list/template.cpp) · [Java](./linked-list/Template.java) |
| [Stack](./stack/) | Expression parsing, balanced brackets, monotonic patterns | [Py](./stack/template.py) · [C++](./stack/template.cpp) · [Java](./stack/Template.java) |
| [Queue](./queue/) | FIFO buffering, level-order traversal, deque | [Py](./queue/template.py) · [C++](./queue/template.cpp) · [Java](./queue/Template.java) |
| [Binary Tree](./binary-tree/) | DFS/BFS traversals, depth, diameter, path sums | [Py](./binary-tree/template.py) · [C++](./binary-tree/template.cpp) · [Java](./binary-tree/Template.java) |
| [Binary Search Tree](./bst/) | Ordered search, successor/predecessor, validation | [Py](./bst/template.py) · [C++](./bst/template.cpp) · [Java](./bst/Template.java) |
| [Heap / Priority Queue](./heap/) | Top-$K$, streaming median, regret greedy scheduling | [Py](./heap/template.py) · [C++](./heap/template.cpp) · [Java](./heap/Template.java) |
| [Disjoint Set (DSU)](./disjoint-set/) | Connectivity, $O(1)$ size, Weighted/Potential DSU, Rollback DSU | [Py](./disjoint-set/template.py) · [Adv Py](./disjoint-set/advanced_dsu.py) · [C++](./disjoint-set/template.cpp) · [Adv C++](./disjoint-set/advanced_dsu.cpp) · [Java](./disjoint-set/Template.java) |

## Advanced Data Structures (Competitive Programming)

| Topic | Key Operations & Use Cases | Templates |
| :--- | :--- | :--- |
| [SortedList / OrderedMultiset](./sorted-list/) | Pure-Python sqrt-bucketed `SortedList` (works on Codeforces), C++20 PBDS and Java TreeMap `OrderedMultiset` | [Py](./sorted-list/template.py) · [C++](./sorted-list/template.cpp) · [Java](./sorted-list/Template.java) |
| [Trie & Binary XOR Trie](./trie/) | Multiplicity prefix trie + flat-array Binary XOR Trie with deletion | [Py](./trie/template.py) · [C++](./trie/template.cpp) |
| [Sparse Table](./sparse-table/) | $O(1)$ static RMQ / GCD / bitwise AND-OR, $O(\log N)$ associative | [Py](./sparse-table/template.py) · [C++](./sparse-table/template.cpp) |
| [Fenwick Tree (BIT)](./fenwick-tree/) | Point BIT + `lower_bound`, Dual-BIT `RangeFenwick`, `XorFenwick` | [Py](./fenwick-tree/template.py) · [C++](./fenwick-tree/template.cpp) |
| [Segment Tree & Lazy Prop](./segment-tree/) | Bottom-up non-commutative Monoid SegTree + `range_add`/`range_assign` Lazy SegTree | [Py](./segment-tree/template.py) · [C++](./segment-tree/template.cpp) |
| [Li Chao Tree (Dynamic CHT)](./li-chao-tree/) | Sparse online `add_line(m, b)` and `query(x)` for min/max linear functions | [Py](./li-chao-tree/template.py) · [C++](./li-chao-tree/template.cpp) |
| [Heavy-Light Decomposition (HLD)](./heavy-light-decomposition/) | 100% iterative HLD with `lca`, `path_ranges` (vertex/edge), and `subtree_range` | [Py](./heavy-light-decomposition/template.py) · [C++](./heavy-light-decomposition/template.cpp) |

---

New to DSA? Start with the [Beginner Guide](../docs/start-here.md) or the [Pattern Recognition Guide](../roadmaps/pattern-recognition.md).
