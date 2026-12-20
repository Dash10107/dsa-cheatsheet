"""Unit and randomized tests for algorithms/dfs-bfs/template.py."""

from __future__ import annotations

import random
from collections import deque

from tests._loader import load_module

dfs_bfs = load_module("algorithms/dfs-bfs/template.py")
TreeNode = dfs_bfs.TreeNode


# ---------------------------------------------------------------------------
# Helpers & Oracles
# ---------------------------------------------------------------------------


def _kahn_can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Independent Kahn's BFS topological sort oracle for course_schedule."""
    adj: list[list[int]] = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prereq in prerequisites:
        adj[prereq].append(course)
        indegree[course] += 1

    queue = deque(i for i in range(num_courses) if indegree[i] == 0)
    visited = 0
    while queue:
        node = queue.popleft()
        visited += 1
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return visited == num_courses


def _run_dfs_recursive(graph: dict[int, list[int]], start: int) -> set[int]:
    visited: set[int] = set()
    dfs_bfs.dfs_recursive(graph, start, visited)
    return visited


# ---------------------------------------------------------------------------
# dfs_recursive, dfs_iterative, and bfs
# ---------------------------------------------------------------------------


def test_graph_traversal_empty_and_missing_start() -> None:
    assert dfs_bfs.dfs_recursive({}, 0) == set()
    assert _run_dfs_recursive({}, 0) == set()
    assert dfs_bfs.dfs_iterative({}, 0) == set()
    assert dfs_bfs.bfs({}, 0) == set()

    graph = {0: [1], 1: []}
    assert dfs_bfs.dfs_recursive(graph, 99) == set()
    assert _run_dfs_recursive(graph, 99) == set()
    assert dfs_bfs.dfs_iterative(graph, 99) == set()
    assert dfs_bfs.bfs(graph, 99) == set()


def test_dfs_recursive_non_empty_visited_and_implicit_leaf() -> None:
    # Missing start must not mutate an existing non-empty visited set
    existing = {0}
    result = dfs_bfs.dfs_recursive({0: []}, 99, existing)
    assert result is existing
    assert existing == {0}

    # Continuing traversal from a valid start with a non-empty visited set
    # traverses reachable unvisited nodes, including leaf neighbors absent as keys
    graph = {0: [1], 3: [4]}
    continuing = {0}
    assert dfs_bfs.dfs_recursive(graph, 3, continuing) == {0, 3, 4}
    assert continuing == {0, 3, 4}

    # Leaf neighbor absent as a key in graph is also visited by iterative DFS and BFS
    implicit_leaf = {0: [1]}
    assert dfs_bfs.dfs_recursive(implicit_leaf, 0) == {0, 1}
    assert dfs_bfs.dfs_iterative(implicit_leaf, 0) == {0, 1}
    assert dfs_bfs.bfs(implicit_leaf, 0) == {0, 1}


def test_graph_traversal_single_node_and_linear_chain() -> None:
    single = {0: []}
    assert _run_dfs_recursive(single, 0) == {0}
    assert dfs_bfs.dfs_iterative(single, 0) == {0}
    assert dfs_bfs.bfs(single, 0) == {0}

    chain = {0: [1], 1: [2], 2: [3], 3: []}
    expected = {0, 1, 2, 3}
    assert _run_dfs_recursive(chain, 0) == expected
    assert dfs_bfs.dfs_iterative(chain, 0) == expected
    assert dfs_bfs.bfs(chain, 0) == expected
    assert _run_dfs_recursive(chain, 2) == {2, 3}
    assert dfs_bfs.dfs_iterative(chain, 2) == {2, 3}
    assert dfs_bfs.bfs(chain, 2) == {2, 3}


def test_graph_traversal_tree_dag_and_cycles() -> None:
    # Diamond DAG
    dag = {0: [1, 2], 1: [3], 2: [3], 3: [4], 4: []}
    assert _run_dfs_recursive(dag, 0) == {0, 1, 2, 3, 4}
    assert dfs_bfs.dfs_iterative(dag, 0) == {0, 1, 2, 3, 4}
    assert dfs_bfs.bfs(dag, 0) == {0, 1, 2, 3, 4}

    # Graph with self-loop and multi-node cycle (must terminate without infinite recursion)
    cyclic = {
        0: [0, 1],
        1: [2],
        2: [0, 3],
        3: [1],
    }
    assert _run_dfs_recursive(cyclic, 0) == {0, 1, 2, 3}
    assert dfs_bfs.dfs_iterative(cyclic, 0) == {0, 1, 2, 3}
    assert dfs_bfs.bfs(cyclic, 0) == {0, 1, 2, 3}


def test_graph_traversal_disconnected_components() -> None:
    graph = {
        0: [1],
        1: [0, 2],
        2: [1],
        3: [4],
        4: [3],
        5: [],
    }
    assert _run_dfs_recursive(graph, 0) == {0, 1, 2}
    assert dfs_bfs.dfs_iterative(graph, 0) == {0, 1, 2}
    assert dfs_bfs.bfs(graph, 0) == {0, 1, 2}

    assert _run_dfs_recursive(graph, 3) == {3, 4}
    assert dfs_bfs.dfs_iterative(graph, 3) == {3, 4}
    assert dfs_bfs.bfs(graph, 3) == {3, 4}

    assert _run_dfs_recursive(graph, 5) == {5}
    assert dfs_bfs.dfs_iterative(graph, 5) == {5}
    assert dfs_bfs.bfs(graph, 5) == {5}


def test_bfs_multi_level_distances_and_shortcuts() -> None:
    # Graph with multiple shortest-path distances (0 -> 1 -> 3 -> 4, shortcut 0 -> 2 -> 4)
    graph = {
        0: [1, 2],
        1: [0, 3],
        2: [0, 4],
        3: [1, 4, 5],
        4: [2, 3, 5],
        5: [3, 4],
    }
    assert dfs_bfs.bfs(graph, 0) == {0, 1, 2, 3, 4, 5}


# ---------------------------------------------------------------------------
# bfs_level_order
# ---------------------------------------------------------------------------


def test_bfs_level_order_cases() -> None:
    assert dfs_bfs.bfs_level_order(None) == []
    assert dfs_bfs.bfs_level_order(TreeNode(42)) == [[42]]

    # Complete binary tree
    complete = TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, TreeNode(6), TreeNode(7)),
    )
    assert dfs_bfs.bfs_level_order(complete) == [[1], [2, 3], [4, 5, 6, 7]]

    # Left-skewed tree
    left_skewed = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
    assert dfs_bfs.bfs_level_order(left_skewed) == [[1], [2], [3], [4]]

    # Right-skewed tree
    right_skewed = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
    assert dfs_bfs.bfs_level_order(right_skewed) == [[1], [2], [3], [4]]

    # Unbalanced tree
    unbalanced = TreeNode(
        3,
        TreeNode(9),
        TreeNode(20, TreeNode(15), TreeNode(7)),
    )
    assert dfs_bfs.bfs_level_order(unbalanced) == [[3], [9, 20], [15, 7]]


# ---------------------------------------------------------------------------
# number_of_islands
# ---------------------------------------------------------------------------


def test_number_of_islands_cases_and_mutation_contract() -> None:
    assert dfs_bfs.number_of_islands([]) == 0
    assert dfs_bfs.number_of_islands([[]]) == 0

    all_water = [["0", "0"], ["0", "0"]]
    assert dfs_bfs.number_of_islands(all_water) == 0

    all_land = [["1", "1"], ["1", "1"]]
    assert dfs_bfs.number_of_islands(all_land) == 1
    # Template marks visited land cells as '0' in place
    assert all_land == [["0", "0"], ["0", "0"]]

    assert dfs_bfs.number_of_islands([["1"]]) == 1
    assert dfs_bfs.number_of_islands([["0"]]) == 0

    # Diagonal-only neighbors must not merge under 4-directional connectivity
    diag = [
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]
    assert dfs_bfs.number_of_islands(diag) == 5
    assert diag == [["0", "0", "0"], ["0", "0", "0"], ["0", "0", "0"]]

    mixed = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert dfs_bfs.number_of_islands(mixed) == 3


# ---------------------------------------------------------------------------
# word_search
# ---------------------------------------------------------------------------


def test_word_search_cases() -> None:
    assert dfs_bfs.word_search([], "A") is False
    assert dfs_bfs.word_search([[]], "A") is False
    assert dfs_bfs.word_search([], "") is False
    assert dfs_bfs.word_search([[]], "") is False

    # Empty word on non-empty board matches immediately at index 0
    assert dfs_bfs.word_search([["A"]], "") is True

    # Single-cell match and mismatch
    assert dfs_bfs.word_search([["A"]], "A") is True
    assert dfs_bfs.word_search([["A"]], "B") is False

    # Prevent cell reuse within the same path
    assert dfs_bfs.word_search([["A", "B"]], "ABA") is False

    # Multi-step backtracking and restoring visited cells across failed branches
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    original = [row[:] for row in board]
    assert dfs_bfs.word_search(board, "ABCCED") is True
    assert board == original
    assert dfs_bfs.word_search(board, "SEE") is True
    assert board == original
    assert dfs_bfs.word_search(board, "ABCB") is False
    assert board == original

    # Failed first branch must restore cells so second branch succeeds
    branch_board = [
        ["A", "B"],
        ["C", "D"],
    ]
    assert dfs_bfs.word_search(branch_board, "ACDB") is True
    assert branch_board == [["A", "B"], ["C", "D"]]


# ---------------------------------------------------------------------------
# course_schedule
# ---------------------------------------------------------------------------


def test_course_schedule_cases() -> None:
    assert dfs_bfs.course_schedule(0, []) is True
    assert dfs_bfs.course_schedule(4, []) is True

    # Linear chain: 0 -> 1 -> 2 -> 3
    assert dfs_bfs.course_schedule(4, [[1, 0], [2, 1], [3, 2]]) is True

    # Diamond DAG
    assert dfs_bfs.course_schedule(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) is True

    # Self-loop
    assert dfs_bfs.course_schedule(1, [[0, 0]]) is False
    assert dfs_bfs.course_schedule(3, [[1, 0], [2, 2]]) is False

    # Direct 2-cycle
    assert dfs_bfs.course_schedule(2, [[0, 1], [1, 0]]) is False

    # Cycle in a disconnected component
    assert dfs_bfs.course_schedule(5, [[1, 0], [3, 2], [2, 3]]) is False

    # Multi-component acyclic graph
    assert dfs_bfs.course_schedule(6, [[1, 0], [3, 2], [5, 4], [4, 2]]) is True


# ---------------------------------------------------------------------------
# binary_tree_zigzag_level_order
# ---------------------------------------------------------------------------


def test_binary_tree_zigzag_level_order_cases() -> None:
    assert dfs_bfs.binary_tree_zigzag_level_order(None) == []
    assert dfs_bfs.binary_tree_zigzag_level_order(TreeNode(7)) == [[7]]

    # 4-level complete binary tree
    complete = TreeNode(
        1,
        TreeNode(2, TreeNode(4, TreeNode(8), TreeNode(9)), TreeNode(5, TreeNode(10), TreeNode(11))),
        TreeNode(
            3, TreeNode(6, TreeNode(12), TreeNode(13)), TreeNode(7, TreeNode(14), TreeNode(15))
        ),
    )
    assert dfs_bfs.binary_tree_zigzag_level_order(complete) == [
        [1],
        [3, 2],
        [4, 5, 6, 7],
        [15, 14, 13, 12, 11, 10, 9, 8],
    ]

    # Left-skewed and right-skewed trees
    left_skewed = TreeNode(1, TreeNode(2, TreeNode(3)))
    right_skewed = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))
    assert dfs_bfs.binary_tree_zigzag_level_order(left_skewed) == [[1], [2], [3]]
    assert dfs_bfs.binary_tree_zigzag_level_order(right_skewed) == [[1], [2], [3]]


# ---------------------------------------------------------------------------
# minimum_depth_binary_tree
# ---------------------------------------------------------------------------


def test_minimum_depth_binary_tree_cases() -> None:
    assert dfs_bfs.minimum_depth_binary_tree(None) == 0
    assert dfs_bfs.minimum_depth_binary_tree(TreeNode(1)) == 1

    # Skewed trees must NOT return 1 when one child is None
    left_skewed = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
    right_skewed = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
    assert dfs_bfs.minimum_depth_binary_tree(left_skewed) == 4
    assert dfs_bfs.minimum_depth_binary_tree(right_skewed) == 4

    # Balanced tree
    balanced = TreeNode(
        1,
        TreeNode(2, TreeNode(4), TreeNode(5)),
        TreeNode(3, TreeNode(6), TreeNode(7)),
    )
    assert dfs_bfs.minimum_depth_binary_tree(balanced) == 3

    # Asymmetric tree: shallow leaf on left (depth 2), deeper subtree on right (depth 3)
    asymmetric = TreeNode(
        3,
        TreeNode(9),
        TreeNode(20, TreeNode(15), TreeNode(7)),
    )
    assert dfs_bfs.minimum_depth_binary_tree(asymmetric) == 2


# ---------------------------------------------------------------------------
# Randomized graph reachability & cycle-detection tests
# ---------------------------------------------------------------------------


def test_randomized_graph_reachability_equivalence() -> None:
    rng = random.Random(2026)

    for trial in range(120):
        n = rng.randint(1, 30)
        directed = trial % 2 == 0
        graph: dict[int, list[int]] = {i: [] for i in range(n)}
        edge_prob = rng.uniform(0.05, 0.35)

        for u in range(n):
            for v in range(n):
                if rng.random() < edge_prob:
                    graph[u].append(v)
                    if not directed and u != v:
                        graph[v].append(u)

        start = rng.randrange(n)
        rec_visited = _run_dfs_recursive(graph, start)
        iter_visited = dfs_bfs.dfs_iterative(graph, start)
        bfs_visited = dfs_bfs.bfs(graph, start)

        assert rec_visited == iter_visited == bfs_visited
        assert start in bfs_visited


def test_randomized_course_schedule_against_kahn_oracle() -> None:
    rng = random.Random(2026)

    for _ in range(150):
        num_courses = rng.randint(0, 25)
        prerequisites: list[list[int]] = []
        if num_courses > 0:
            edge_count = rng.randint(0, num_courses * 2)
            for _ in range(edge_count):
                course = rng.randrange(num_courses)
                prereq = rng.randrange(num_courses)
                prerequisites.append([course, prereq])

        expected = _kahn_can_finish(num_courses, prerequisites)
        assert dfs_bfs.course_schedule(num_courses, prerequisites) is expected
