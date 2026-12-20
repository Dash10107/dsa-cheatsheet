"""Unit tests for the binary tree Python template."""

from __future__ import annotations

import random

from tests._loader import load_module

bt = load_module("data-structures/binary-tree/template.py")


def _left_chain(values: list[int]) -> bt.TreeNode | None:
    root = None
    for val in reversed(values):
        root = bt.TreeNode(val, root)
    return root


def _round_trip(root: bt.TreeNode | None) -> bt.TreeNode | None:
    walker = bt.BinaryTree()
    preorder = walker.preorder_traversal(root)
    inorder = walker.inorder_traversal(root)
    rebuilt = bt.build_tree(preorder, inorder)
    assert walker.preorder_traversal(rebuilt) == preorder
    assert walker.inorder_traversal(rebuilt) == inorder
    assert walker.postorder_traversal(rebuilt) == walker.postorder_traversal(root)
    assert bt.level_order(rebuilt) == bt.level_order(root)
    assert bt.max_depth(rebuilt) == bt.max_depth(root)
    return rebuilt


def test_tree_node_defaults() -> None:
    node = bt.TreeNode()
    assert node.val == 0
    assert node.left is None
    assert node.right is None

    left, right = bt.TreeNode(-1), bt.TreeNode(1)
    parent = bt.TreeNode(0, left, right)
    assert (parent.val, parent.left, parent.right) == (0, left, right)


def test_empty_binary_tree() -> None:
    tree = bt.BinaryTree()
    assert tree.root is None
    assert tree.inorder_traversal(tree.root) == []
    assert tree.preorder_traversal(tree.root) == []
    assert tree.postorder_traversal(tree.root) == []
    assert bt.max_depth(tree.root) == 0
    assert bt.is_symmetric(tree.root) is True
    assert bt.level_order(tree.root) == []
    assert bt.validate_bst(tree.root) is True
    # With no node the template keeps its negative-infinity sentinel.
    assert bt.max_path_sum(tree.root) == float("-inf")


def test_insert_fills_level_order() -> None:
    tree = bt.BinaryTree()
    for val in [1, 2, 3, 4, 5]:
        tree.insert(val)

    assert tree.root.val == 1
    assert bt.level_order(tree.root) == [[1], [2, 3], [4, 5]]
    assert tree.preorder_traversal(tree.root) == [1, 2, 4, 5, 3]
    assert tree.inorder_traversal(tree.root) == [4, 2, 5, 1, 3]
    assert tree.postorder_traversal(tree.root) == [4, 5, 2, 3, 1]


def test_traversals_and_depth_on_skewed_trees() -> None:
    n = 150
    left_skewed = _left_chain(list(range(n)))
    assert bt.max_depth(left_skewed) == n
    assert bt.level_order(left_skewed) == [[val] for val in range(n)]
    assert bt.is_symmetric(left_skewed) is False

    walker = bt.BinaryTree()
    assert walker.preorder_traversal(left_skewed) == list(range(n))
    assert walker.inorder_traversal(left_skewed) == list(range(n - 1, -1, -1))
    assert walker.postorder_traversal(left_skewed) == list(range(n - 1, -1, -1))

    right_skewed = bt.TreeNode(0)
    node = right_skewed
    for val in range(1, n):
        node.right = bt.TreeNode(val)
        node = node.right
    assert bt.max_depth(right_skewed) == n
    assert bt.level_order(right_skewed) == [[val] for val in range(n)]
    assert bt.is_symmetric(right_skewed) is False


def test_single_node_trees() -> None:
    root = bt.TreeNode(42)
    assert bt.max_depth(root) == 1
    assert bt.is_symmetric(root) is True
    assert bt.level_order(root) == [[42]]
    assert bt.validate_bst(root) is True
    assert bt.max_path_sum(root) == 42

    walker = bt.BinaryTree()
    assert walker.preorder_traversal(root) == [42]
    assert walker.inorder_traversal(root) == [42]
    assert walker.postorder_traversal(root) == [42]


def test_is_symmetric() -> None:
    mirror = bt.TreeNode(
        1,
        bt.TreeNode(2, bt.TreeNode(3), bt.TreeNode(4)),
        bt.TreeNode(2, bt.TreeNode(4), bt.TreeNode(3)),
    )
    assert bt.is_symmetric(mirror) is True

    value_mismatch = bt.TreeNode(
        1,
        bt.TreeNode(2, bt.TreeNode(3), bt.TreeNode(4)),
        bt.TreeNode(2, bt.TreeNode(4), bt.TreeNode(5)),
    )
    assert bt.is_symmetric(value_mismatch) is False

    missing_child = bt.TreeNode(1, bt.TreeNode(2), bt.TreeNode(2, bt.TreeNode(2)))
    assert bt.is_symmetric(missing_child) is False
    assert bt.is_symmetric(bt.TreeNode(1, bt.TreeNode(2))) is False


def test_level_order_ragged_tree() -> None:
    root = bt.TreeNode(1, bt.TreeNode(2, bt.TreeNode(4)), bt.TreeNode(3))
    assert bt.level_order(root) == [[1], [2, 3], [4]]


def test_validate_bst() -> None:
    valid = bt.TreeNode(
        8,
        bt.TreeNode(3, bt.TreeNode(1), bt.TreeNode(6)),
        bt.TreeNode(10, None, bt.TreeNode(14)),
    )
    assert bt.validate_bst(valid) is True

    # Locally ordered but 4 sits in the left subtree of 5.
    not_globally_ordered = bt.TreeNode(5, bt.TreeNode(1), bt.TreeNode(7, bt.TreeNode(4)))
    assert bt.validate_bst(not_globally_ordered) is False

    # Strict bounds make duplicate values invalid on either side.
    assert bt.validate_bst(bt.TreeNode(2, bt.TreeNode(2))) is False
    assert bt.validate_bst(bt.TreeNode(2, None, bt.TreeNode(2))) is False
    assert bt.validate_bst(bt.TreeNode(5, bt.TreeNode(5, bt.TreeNode(5)))) is False


def test_max_path_sum_all_negative() -> None:
    assert bt.max_path_sum(bt.TreeNode(-5)) == -5
    assert bt.max_path_sum(bt.TreeNode(-3, bt.TreeNode(-2), bt.TreeNode(-1))) == -1
    assert bt.max_path_sum(_left_chain([-1, -2, -3])) == -1

    # A positive branch that does not pass through the root still wins.
    assert bt.max_path_sum(bt.TreeNode(-5, bt.TreeNode(10), bt.TreeNode(4))) == 10


def test_max_path_sum_mixed_values() -> None:
    root = bt.TreeNode(
        -10,
        bt.TreeNode(9),
        bt.TreeNode(20, bt.TreeNode(15), bt.TreeNode(7)),
    )
    assert bt.max_path_sum(root) == 42
    assert bt.max_path_sum(bt.TreeNode(1, bt.TreeNode(2), bt.TreeNode(3))) == 6
    assert bt.max_path_sum(bt.TreeNode(2, bt.TreeNode(-1))) == 2


def test_build_tree_round_trip() -> None:
    root = bt.TreeNode(
        3,
        bt.TreeNode(9, None, bt.TreeNode(2)),
        bt.TreeNode(20, bt.TreeNode(15), bt.TreeNode(7)),
    )
    walker = bt.BinaryTree()
    rebuilt = bt.build_tree(walker.preorder_traversal(root), walker.inorder_traversal(root))
    assert walker.preorder_traversal(rebuilt) == [3, 9, 2, 20, 15, 7]
    assert walker.inorder_traversal(rebuilt) == [9, 2, 3, 15, 20, 7]
    assert walker.postorder_traversal(rebuilt) == [2, 9, 15, 7, 20, 3]
    assert bt.level_order(rebuilt) == [[3], [9, 20], [2, 15, 7]]

    assert bt.build_tree([], []) is None
    assert bt.build_tree([1], [1]).val == 1


def test_build_tree_round_trips_skewed_and_random_trees() -> None:
    assert _round_trip(None) is None
    assert _round_trip(bt.TreeNode(0)) is not None
    assert _round_trip(_left_chain(list(range(100)))) is not None

    rng = random.Random(80)
    for _ in range(40):
        values = rng.sample(range(-100, 101), rng.randint(1, 30))
        tree = bt.BinaryTree()
        for val in values:
            tree.insert(val)
        assert _round_trip(tree.root) is not None
