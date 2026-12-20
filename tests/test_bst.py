"""Unit and randomized tests for data-structures/bst/template.py."""

from __future__ import annotations

import random

from tests._loader import load_module

bst_mod = load_module("data-structures/bst/template.py")
TreeNode = bst_mod.TreeNode
BST = bst_mod.BST


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def inorder_values(root: TreeNode | None) -> list[int]:
    if root is None:
        return []
    return inorder_values(root.left) + [root.val] + inorder_values(root.right)


def check_balanced_and_height(root: TreeNode | None) -> tuple[bool, int]:
    if root is None:
        return True, 0
    left_ok, left_h = check_balanced_and_height(root.left)
    right_ok, right_h = check_balanced_and_height(root.right)
    balanced = left_ok and right_ok and abs(left_h - right_h) <= 1
    return balanced, 1 + max(left_h, right_h)


def build_bst_from_values(values: list[int]) -> TreeNode | None:
    root: TreeNode | None = None
    for v in values:
        root = bst_mod.insert_into_bst(root, v)
    return root


# ---------------------------------------------------------------------------
# TreeNode and BST
# ---------------------------------------------------------------------------


def test_treenode_defaults_and_custom_fields() -> None:
    default_node = TreeNode()
    assert default_node.val == 0
    assert default_node.left is None
    assert default_node.right is None

    left = TreeNode(1)
    right = TreeNode(3)
    parent = TreeNode(2, left, right)
    assert parent.val == 2
    assert parent.left is left
    assert parent.right is right


def test_bst_insert_search_and_inorder_invariant() -> None:
    tree = BST()
    assert tree.root is None
    assert tree.search(10) is None

    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        tree.insert(v)

    assert inorder_values(tree.root) == sorted(values)
    assert bst_mod.validate_bst(tree.root)

    # Duplicate insertion is ignored
    tree.insert(40)
    assert inorder_values(tree.root) == sorted(values)

    for v in values:
        found = tree.search(v)
        assert found is not None
        assert found.val == v

    assert tree.search(10) is None
    assert tree.search(99) is None


def test_bst_delete_cases() -> None:
    # Delete on empty tree is a safe no-op
    empty = BST()
    empty.delete(42)
    assert empty.root is None

    # Delete missing node leaves tree unchanged
    tree = BST()
    for v in [50, 30, 70, 20, 40, 60, 80, 65]:
        tree.insert(v)
    tree.delete(999)
    assert inorder_values(tree.root) == [20, 30, 40, 50, 60, 65, 70, 80]

    # Delete leaf node (20)
    tree.delete(20)
    assert tree.search(20) is None
    assert inorder_values(tree.root) == [30, 40, 50, 60, 65, 70, 80]
    assert bst_mod.validate_bst(tree.root)

    # Delete single-right-child node (30 -> 40)
    tree.delete(30)
    assert tree.search(30) is None
    assert inorder_values(tree.root) == [40, 50, 60, 65, 70, 80]
    assert bst_mod.validate_bst(tree.root)

    # Delete single-right-child node (60 -> 65)
    tree.delete(60)
    assert tree.search(60) is None
    assert inorder_values(tree.root) == [40, 50, 65, 70, 80]
    assert bst_mod.validate_bst(tree.root)

    # Delete two-child node (70 has children 65 and 80; successor is 80)
    tree.delete(70)
    assert tree.search(70) is None
    assert inorder_values(tree.root) == [40, 50, 65, 80]
    assert bst_mod.validate_bst(tree.root)

    # Delete root with two children (50; successor is 65)
    tree.delete(50)
    assert tree.search(50) is None
    assert tree.root is not None
    assert tree.root.val == 65
    assert inorder_values(tree.root) == [40, 65, 80]
    assert bst_mod.validate_bst(tree.root)

    # Delete remaining nodes including single-left-child and final root
    tree.delete(80)
    assert inorder_values(tree.root) == [40, 65]
    tree.delete(65)  # single-left-child root
    assert tree.root is not None
    assert tree.root.val == 40
    tree.delete(40)  # last node
    assert tree.root is None


# ---------------------------------------------------------------------------
# Standalone BST operations
# ---------------------------------------------------------------------------


def test_search_bst() -> None:
    assert bst_mod.search_bst(None, 5) is None

    root = build_bst_from_values([8, 3, 10, 1, 6, 14, 4, 7, 13])
    for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        node = bst_mod.search_bst(root, v)
        assert node is not None
        assert node.val == v

    for missing in [0, 2, 5, 9, 15]:
        assert bst_mod.search_bst(root, missing) is None


def test_insert_into_bst() -> None:
    root = bst_mod.insert_into_bst(None, 10)
    assert root is not None
    assert root.val == 10
    assert inorder_values(root) == [10]

    for v in [5, 15, 2, 7, 12, 20]:
        root = bst_mod.insert_into_bst(root, v)

    assert inorder_values(root) == [2, 5, 7, 10, 12, 15, 20]
    assert bst_mod.validate_bst(root)


def test_validate_bst() -> None:
    # Empty tree and single node
    assert bst_mod.validate_bst(None) is True
    assert bst_mod.validate_bst(TreeNode(42)) is True

    # Valid multi-level BST
    valid = build_bst_from_values([10, 5, 15, 2, 7, 12, 20])
    assert bst_mod.validate_bst(valid) is True

    # Invalid immediate left child (left >= root)
    bad_left = TreeNode(10, TreeNode(12), TreeNode(15))
    assert bst_mod.validate_bst(bad_left) is False

    # Invalid immediate right child (right <= root)
    bad_right = TreeNode(10, TreeNode(5), TreeNode(8))
    assert bst_mod.validate_bst(bad_right) is False

    # Deep subtree ancestor violation: 12 is in right subtree of 10, but < 10? No, 6 is in
    # left subtree of 15 which is right of 10: 6 < 10 violates root's lower bound.
    deep_violation = TreeNode(
        10,
        TreeNode(5, TreeNode(2), TreeNode(7)),
        TreeNode(15, TreeNode(6), TreeNode(20)),
    )
    assert bst_mod.validate_bst(deep_violation) is False

    # Duplicate values violate strict BST ordering
    dup_left = TreeNode(10, TreeNode(10), None)
    dup_right = TreeNode(10, None, TreeNode(10))
    assert bst_mod.validate_bst(dup_left) is False
    assert bst_mod.validate_bst(dup_right) is False


def test_lowest_common_ancestor() -> None:
    assert bst_mod.lowest_common_ancestor(None, TreeNode(1), TreeNode(2)) is None

    root = build_bst_from_values([6, 2, 8, 0, 4, 7, 9, 3, 5])
    n0 = bst_mod.search_bst(root, 0)
    n2 = bst_mod.search_bst(root, 2)
    n3 = bst_mod.search_bst(root, 3)
    n4 = bst_mod.search_bst(root, 4)
    n5 = bst_mod.search_bst(root, 5)
    n8 = bst_mod.search_bst(root, 8)
    n9 = bst_mod.search_bst(root, 9)
    assert n0 and n2 and n3 and n4 and n5 and n8 and n9

    # Nodes in left and right subtrees -> root
    assert bst_mod.lowest_common_ancestor(root, n2, n8) is root
    assert bst_mod.lowest_common_ancestor(root, n0, n9) is root

    # Both nodes in left subtree
    assert bst_mod.lowest_common_ancestor(root, n3, n5) is n4
    assert bst_mod.lowest_common_ancestor(root, n0, n5) is n2

    # One node is ancestor of the other
    assert bst_mod.lowest_common_ancestor(root, n2, n4) is n2
    assert bst_mod.lowest_common_ancestor(root, root, n9) is root

    # Same-node query and single-node tree
    assert bst_mod.lowest_common_ancestor(root, n4, n4) is n4
    single = TreeNode(1)
    assert bst_mod.lowest_common_ancestor(single, single, single) is single


def test_kth_smallest() -> None:
    # Balanced BST
    balanced = build_bst_from_values([5, 3, 7, 2, 4, 6, 8])
    for k, expected in enumerate([2, 3, 4, 5, 6, 7, 8], start=1):
        assert bst_mod.kth_smallest(balanced, k) == expected

    # Right-skewed BST
    right_skewed = build_bst_from_values([1, 2, 3, 4, 5])
    assert bst_mod.kth_smallest(right_skewed, 1) == 1
    assert bst_mod.kth_smallest(right_skewed, 3) == 3
    assert bst_mod.kth_smallest(right_skewed, 5) == 5

    # Left-skewed BST
    left_skewed = build_bst_from_values([50, 40, 30, 20, 10])
    assert bst_mod.kth_smallest(left_skewed, 1) == 10
    assert bst_mod.kth_smallest(left_skewed, 3) == 30
    assert bst_mod.kth_smallest(left_skewed, 5) == 50


def test_recover_bst() -> None:
    # Swapped adjacent nodes in in-order traversal (3 and 4)
    adj = build_bst_from_values([4, 2, 6, 1, 3, 5, 7])
    n3 = bst_mod.search_bst(adj, 3)
    assert n3 is not None and adj is not None
    n3.val, adj.val = adj.val, n3.val  # root (4) swapped with adjacent in-order (3)
    assert not bst_mod.validate_bst(adj)

    bst_mod.recover_bst(adj)
    assert bst_mod.validate_bst(adj)
    assert inorder_values(adj) == [1, 2, 3, 4, 5, 6, 7]

    # Swapped non-adjacent nodes (2 and 6)
    non_adj = build_bst_from_values([4, 2, 6, 1, 3, 5, 7])
    n2 = bst_mod.search_bst(non_adj, 2)
    n6 = bst_mod.search_bst(non_adj, 6)
    assert n2 is not None and n6 is not None
    n2.val, n6.val = n6.val, n2.val
    assert not bst_mod.validate_bst(non_adj)

    bst_mod.recover_bst(non_adj)
    assert bst_mod.validate_bst(non_adj)
    assert inorder_values(non_adj) == [1, 2, 3, 4, 5, 6, 7]

    # Swapped root with non-adjacent leaf (4 and 7)
    root_swap = build_bst_from_values([4, 2, 6, 1, 3, 5, 7])
    n7 = bst_mod.search_bst(root_swap, 7)
    assert n7 is not None and root_swap is not None
    root_swap.val, n7.val = n7.val, root_swap.val
    assert not bst_mod.validate_bst(root_swap)

    bst_mod.recover_bst(root_swap)
    assert bst_mod.validate_bst(root_swap)
    assert inorder_values(root_swap) == [1, 2, 3, 4, 5, 6, 7]


def test_sorted_array_to_bst() -> None:
    assert bst_mod.sorted_array_to_bst([]) is None

    single = bst_mod.sorted_array_to_bst([42])
    assert single is not None
    assert single.val == 42
    assert inorder_values(single) == [42]
    assert check_balanced_and_height(single)[0] is True

    for arr in ([1, 2, 3, 4], [1, 2, 3, 4, 5], [-10, -3, 0, 5, 9]):
        tree = bst_mod.sorted_array_to_bst(arr)
        assert inorder_values(tree) == arr
        assert bst_mod.validate_bst(tree) is True
        assert check_balanced_and_height(tree)[0] is True


def test_sorted_array_to_bst_randomized() -> None:
    rng = random.Random(2026)
    for size in range(1, 60):
        nums = sorted(rng.sample(range(-500, 500), size))
        tree = bst_mod.sorted_array_to_bst(nums)
        assert inorder_values(tree) == nums
        assert bst_mod.validate_bst(tree) is True
        assert check_balanced_and_height(tree)[0] is True
