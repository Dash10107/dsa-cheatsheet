"""Unit and randomized tests for data-structures/linked-list/template.py."""

from __future__ import annotations

import random

from tests._loader import load_module

ll_mod = load_module("data-structures/linked-list/template.py")
ListNode = ll_mod.ListNode
LinkedList = ll_mod.LinkedList


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _build_list(values: list[int]) -> ll_mod.ListNode | None:
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next


def _to_list(head: ll_mod.ListNode | None) -> list[int]:
    values: list[int] = []
    curr = head
    while curr is not None:
        values.append(curr.val)
        curr = curr.next
    return values


def _int_to_digits(num: int) -> list[int]:
    if num == 0:
        return [0]
    digits: list[int] = []
    while num > 0:
        digits.append(num % 10)
        num //= 10
    return digits


def _digits_to_int(digits: list[int]) -> int:
    total = 0
    for idx, digit in enumerate(digits):
        total += digit * (10**idx)
    return total


# ---------------------------------------------------------------------------
# ListNode & LinkedList
# ---------------------------------------------------------------------------


def test_list_node_defaults_and_chaining() -> None:
    default_node = ListNode()
    assert default_node.val == 0
    assert default_node.next is None

    tail = ListNode(20)
    head = ListNode(10, tail)
    assert head.val == 10
    assert head.next is tail
    assert head.next.val == 20
    assert head.next.next is None


def test_linked_list_empty_append_prepend_delete_display() -> None:
    ll = LinkedList()
    assert ll.head is None
    assert ll.display() == []

    # Deleting from an empty list is a no-op
    ll.delete(42)
    assert ll.head is None
    assert ll.display() == []

    # Append and prepend
    ll.append(2)
    ll.append(3)
    ll.prepend(1)
    ll.append(2)
    assert ll.display() == [1, 2, 3, 2]

    # Delete non-existent value is a no-op
    ll.delete(99)
    assert ll.display() == [1, 2, 3, 2]

    # Delete removes only the first matching occurrence
    ll.delete(2)
    assert ll.display() == [1, 3, 2]

    # Delete head
    ll.delete(1)
    assert ll.display() == [3, 2]

    # Delete tail
    ll.delete(2)
    assert ll.display() == [3]

    # Delete only remaining node
    ll.delete(3)
    assert ll.head is None
    assert ll.display() == []


def test_linked_list_randomized_against_python_list() -> None:
    rng = random.Random(42)

    for _ in range(50):
        ll = LinkedList()
        ref: list[int] = []

        for _ in range(100):
            op = rng.choices(["append", "prepend", "delete"], weights=[45, 30, 25])[0]
            val = rng.randint(-10, 10)
            if op == "append":
                ll.append(val)
                ref.append(val)
            elif op == "prepend":
                ll.prepend(val)
                ref.insert(0, val)
            else:
                ll.delete(val)
                if val in ref:
                    ref.remove(val)

            assert ll.display() == ref


# ---------------------------------------------------------------------------
# reverse_list
# ---------------------------------------------------------------------------


def test_reverse_list_edge_cases() -> None:
    assert ll_mod.reverse_list(None) is None

    single = _build_list([7])
    rev_single = ll_mod.reverse_list(single)
    assert _to_list(rev_single) == [7]

    multi = _build_list([1, 2, 3, 4])
    rev_multi = ll_mod.reverse_list(multi)
    assert _to_list(rev_multi) == [4, 3, 2, 1]
    assert _to_list(ll_mod.reverse_list(rev_multi)) == [1, 2, 3, 4]


def test_reverse_list_randomized() -> None:
    rng = random.Random(101)
    for _ in range(200):
        values = [rng.randint(-100, 100) for _ in range(rng.randint(0, 30))]
        head = _build_list(values)
        assert _to_list(ll_mod.reverse_list(head)) == list(reversed(values))


# ---------------------------------------------------------------------------
# merge_two_lists
# ---------------------------------------------------------------------------


def test_merge_two_lists_edge_cases() -> None:
    assert ll_mod.merge_two_lists(None, None) is None
    assert _to_list(ll_mod.merge_two_lists(None, _build_list([1, 3]))) == [1, 3]
    assert _to_list(ll_mod.merge_two_lists(_build_list([2, 4]), None)) == [2, 4]
    assert _to_list(ll_mod.merge_two_lists(_build_list([5]), _build_list([5]))) == [5, 5]
    assert _to_list(ll_mod.merge_two_lists(_build_list([1, 2, 4]), _build_list([1, 3, 4]))) == [
        1,
        1,
        2,
        3,
        4,
        4,
    ]


def test_merge_two_lists_randomized() -> None:
    rng = random.Random(202)
    for _ in range(200):
        a = sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 25)))
        b = sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 25)))
        merged = ll_mod.merge_two_lists(_build_list(a), _build_list(b))
        assert _to_list(merged) == sorted(a + b)


# ---------------------------------------------------------------------------
# add_two_numbers
# ---------------------------------------------------------------------------


def test_add_two_numbers_edge_cases() -> None:
    assert ll_mod.add_two_numbers(None, None) is None
    assert _to_list(ll_mod.add_two_numbers(None, _build_list([3, 2]))) == [3, 2]
    assert _to_list(ll_mod.add_two_numbers(_build_list([3, 2]), None)) == [3, 2]

    # 0 + 0 = 0
    assert _to_list(ll_mod.add_two_numbers(_build_list([0]), _build_list([0]))) == [0]

    # 999 + 1 = 1000 (multi-digit carry and unequal lengths)
    l1 = _build_list([9, 9, 9])
    l2 = _build_list([1])
    assert _to_list(ll_mod.add_two_numbers(l1, l2)) == [0, 0, 0, 1]
    assert _to_list(ll_mod.add_two_numbers(_build_list([1]), _build_list([9, 9, 9]))) == [
        0,
        0,
        0,
        1,
    ]
    # Inputs remain unmutated
    assert _to_list(l1) == [9, 9, 9]
    assert _to_list(l2) == [1]

    # Carry creating extra digit at the end: 5 + 5 = 10
    assert _to_list(ll_mod.add_two_numbers(_build_list([5]), _build_list([5]))) == [0, 1]


def test_add_two_numbers_randomized() -> None:
    rng = random.Random(303)
    for _ in range(250):
        a = rng.randint(0, 10**12)
        b = rng.randint(0, 10**12)
        l1 = _build_list(_int_to_digits(a))
        l2 = _build_list(_int_to_digits(b))
        result = _to_list(ll_mod.add_two_numbers(l1, l2))
        assert _digits_to_int(result) == a + b
        assert result == _int_to_digits(a + b)


# ---------------------------------------------------------------------------
# remove_nth_from_end
# ---------------------------------------------------------------------------


def test_remove_nth_from_end_edge_cases() -> None:
    # Empty list
    assert ll_mod.remove_nth_from_end(None, 1) is None
    assert ll_mod.remove_nth_from_end(None, 0) is None

    # Single-node list: remove only node, and n > length
    assert ll_mod.remove_nth_from_end(_build_list([10]), 1) is None
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([10]), 2)) == [10]

    # Multi-node: remove head, middle, tail, n == 0, n > length
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([1, 2, 3, 4]), 4)) == [2, 3, 4]
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([1, 2, 3, 4]), 2)) == [1, 2, 4]
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([1, 2, 3, 4]), 1)) == [1, 2, 3]
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([1, 2, 3, 4]), 0)) == [1, 2, 3, 4]
    assert _to_list(ll_mod.remove_nth_from_end(_build_list([1, 2, 3, 4]), 5)) == [1, 2, 3, 4]


def test_remove_nth_from_end_randomized() -> None:
    rng = random.Random(404)
    for _ in range(250):
        values = [rng.randint(-50, 50) for _ in range(rng.randint(0, 25))]
        n = rng.randint(0, len(values) + 3)
        expected = list(values)
        if 1 <= n <= len(expected):
            expected.pop(len(expected) - n)
        result = ll_mod.remove_nth_from_end(_build_list(values), n)
        assert _to_list(result) == expected


# ---------------------------------------------------------------------------
# has_cycle
# ---------------------------------------------------------------------------


def test_has_cycle_acyclic_and_cyclic_cases() -> None:
    # Acyclic: None, 1-node, multi-node
    assert ll_mod.has_cycle(None) is False
    assert ll_mod.has_cycle(ListNode(1)) is False
    assert ll_mod.has_cycle(_build_list([1, 2, 3, 4])) is False

    # Cyclic: 1-node self-loop
    self_loop = ListNode(1)
    self_loop.next = self_loop
    assert ll_mod.has_cycle(self_loop) is True

    # Cyclic: tail-to-head (pos = 0)
    n1, n2, n3 = ListNode(1), ListNode(2), ListNode(3)
    n1.next = n2
    n2.next = n3
    n3.next = n1
    assert ll_mod.has_cycle(n1) is True

    # Cyclic: tail-to-middle
    m1, m2, m3, m4 = ListNode(1), ListNode(2), ListNode(3), ListNode(4)
    m1.next = m2
    m2.next = m3
    m3.next = m4
    m4.next = m2
    assert ll_mod.has_cycle(m1) is True

    # Cyclic: tail-to-tail self-loop on multi-node list
    t1, t2, t3 = ListNode(1), ListNode(2), ListNode(3)
    t1.next = t2
    t2.next = t3
    t3.next = t3
    assert ll_mod.has_cycle(t1) is True


def test_has_cycle_randomized() -> None:
    rng = random.Random(505)
    for _ in range(200):
        length = rng.randint(1, 35)
        nodes = [ListNode(i) for i in range(length)]
        for i in range(length - 1):
            nodes[i].next = nodes[i + 1]

        make_cycle = rng.random() < 0.5
        if make_cycle:
            target = rng.randrange(length)
            nodes[-1].next = nodes[target]

        assert ll_mod.has_cycle(nodes[0]) is make_cycle
