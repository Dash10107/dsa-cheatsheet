# Linked List Data Structure

> **Templates:** [Python (`template.py`)](./template.py) · [C++20 (`template.cpp`)](./template.cpp) · [Java (`Template.java`)](./Template.java)
> **Fast setup:** Install [**DSA Templates** for VS Code](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) (`ext install dash10107.dsa-templates`) or the CLI (`pip install dsa-templates` · `npx dsa-templates setup`).

A Linked List chains dynamically allocated nodes via `next` (and optionally `prev`) pointers, enabling $O(1)$ splice/delete once a node pointer is known—most famously paired with a HashMap in **LRU / LFU Cache** designs.

## Visual Diagram (Pointer Rewiring)

```text
Singly linked list: delete the node after prev

  before:  dummy -> [1] -> [2] -> [3] -> None
                   prev   node
  step  :  prev.next = node.next
  after :  dummy -> [1] ---------> [3] -> None

Singly linked list: reverse in place (save nxt first!)

  prev = None, curr = [1]
  None <- [1]    [2] -> [3] -> None      nxt = curr.next; curr.next = prev
          prev   curr
  None <- [1] <- [2]    [3] -> None      prev = curr; curr = nxt
                 prev   curr
  None <- [1] <- [2] <- [3]              curr = None -> new head = prev

Doubly linked list: O(1) delete of a known node (LRU cache)

  before:  head <-> [A] <-> [B] <-> [C] <-> tail
  step 1:  B.prev.next = B.next          [A].next -> [C]
  step 2:  B.next.prev = B.prev          [C].prev -> [A]
  after :  head <-> [A] <-----------> [C] <-> tail
```

## Core Patterns & Recognition Signals

| Pattern | When to Use | Time / Space |
| :--- | :--- | :--- |
| **Dummy (Sentinel) Head** | Any problem that may delete, insert, or reorder the original head | $O(N)$ / $O(1)$ |
| **Fast & Slow Pointers (Floyd's Tortoise & Hare)** | Find middle node, detect cycle, find cycle entry node, check palindrome | $O(N)$ / $O(1)$ |
| **In-Place Reversal (`prev, curr, nxt`)** | Reverse full list, reverse sublist `[l, r]`, reverse in $k$-groups | $O(N)$ / $O(1)$ |
| **Doubly Linked List + HashMap** | $O(1)$ LRU Cache, LFU Cache, Browser History, Text Editor cursor | $O(1)$ per op |
| **Min-Heap Merge** | Merge $K$ sorted linked lists | $O(N \log K)$ / $O(K)$ |

## Complexity Cheat Table

| Operation | Singly Linked List | Doubly Linked List |
| :--- | :--- | :--- |
| Access $k$-th element | $O(N)$ | $O(N)$ |
| Insert / Delete at Head | $O(1)$ | $O(1)$ |
| Delete Given Node Pointer | $O(N)$ (need `prev`) | **$O(1)$** |
| Reverse Entire List | $O(N)$ time, $O(1)$ space | $O(N)$ time, $O(1)$ space |

## Common Pitfalls & Edge Cases

- **Always use a dummy node (`dummy = ListNode(0, head)`):** Eliminates 90% of null-pointer bugs when the head itself changes (merge, remove $n$-th from end, partition, reverse $k$-group).
- **Save `nxt = curr.next` before rewiring `curr.next = prev`:** Overwriting `curr.next` first leaks the remainder of the list.
- **Even-length middle choice:**
  - `fast = head` stops `slow` at the **second** middle (good for palindrome second-half start).
  - `fast = head.next` stops `slow` at the **first** middle (required when splitting a list for Merge Sort so a 2-node list actually splits into `1 + 1` instead of looping forever!).
- **C++ memory safety:** Never dereference `fast->next->next` without checking `while (fast && fast->next)`.

## Curated Problem Ladder

### Easy
- [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
- [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
- [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)

### Medium
- [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)
- [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
- [142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) (Floyd's entry point)
- [143. Reorder List](https://leetcode.com/problems/reorder-list/) (middle + reverse + interleave)
- [146. LRU Cache](https://leetcode.com/problems/lru-cache/) (Doubly Linked List + HashMap)
- [148. Sort List](https://leetcode.com/problems/sort-list/) (Merge Sort on Linked List)

### Hard
- [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
- [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/)
- [460. LFU Cache](https://leetcode.com/problems/lfu-cache/)
