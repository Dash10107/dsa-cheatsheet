"""Unit and randomized tests for data-structures/queue/template.py."""

from __future__ import annotations

import random
from collections import Counter, deque

from tests._loader import load_module

queue_mod = load_module("data-structures/queue/template.py")
Queue = queue_mod.Queue
MyQueue = queue_mod.MyQueue
HitCounter = queue_mod.design_hit_counter()


# ---------------------------------------------------------------------------
# Helpers & Oracles
# ---------------------------------------------------------------------------


def _brute_sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k <= 0 or k > len(nums):
        return []
    return [max(nums[i : i + k]) for i in range(len(nums) - k + 1)]


def _oracle_task_scheduler(tasks: list[str], n: int) -> int:
    if not tasks:
        return 0
    freq = Counter(tasks)
    max_freq = max(freq.values())
    count_max_freq = sum(1 for v in freq.values() if v == max_freq)
    return max(len(tasks), (max_freq - 1) * (n + 1) + count_max_freq)


# ---------------------------------------------------------------------------
# Queue
# ---------------------------------------------------------------------------


def test_queue_empty_and_single_element() -> None:
    q = Queue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.front() is None
    assert q.dequeue() is None
    assert str(q) == "[]"

    q.enqueue(42)
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.front() == 42
    assert q.size() == 1
    assert q.dequeue() == 42
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.front() is None
    assert q.dequeue() is None


def test_queue_fifo_cycles_and_special_values() -> None:
    q = Queue()
    values = [None, 0, -5, 10, "x"]
    for v in values:
        q.enqueue(v)

    assert q.size() == len(values)
    assert q.is_empty() is False
    assert q.front() is None

    assert q.dequeue() is None
    assert q.front() == 0
    assert q.dequeue() == 0
    assert q.dequeue() == -5

    q.enqueue(99)
    q.enqueue(-100)
    assert q.size() == 4
    assert [q.dequeue() for _ in range(4)] == [10, "x", 99, -100]
    assert q.is_empty() is True
    assert q.dequeue() is None


def test_queue_randomized_against_deque() -> None:
    rng = random.Random(2026)

    for _ in range(40):
        q = Queue()
        ref: deque[int | None] = deque()

        for _ in range(150):
            op = rng.choices(["enqueue", "dequeue", "front", "size"], weights=[45, 30, 15, 10])[0]
            if op == "enqueue":
                val = None if rng.random() < 0.1 else rng.randint(-50, 50)
                q.enqueue(val)
                ref.append(val)
            elif op == "dequeue":
                expected = ref.popleft() if ref else None
                assert q.dequeue() == expected
            elif op == "front":
                expected = ref[0] if ref else None
                assert q.front() == expected
            else:
                assert q.size() == len(ref)
                assert q.is_empty() is (len(ref) == 0)

        while ref:
            assert q.dequeue() == ref.popleft()
        assert q.is_empty() is True
        assert q.size() == 0


# ---------------------------------------------------------------------------
# MyQueue (two-stack queue)
# ---------------------------------------------------------------------------


def test_my_queue_empty_and_single_element() -> None:
    q = MyQueue()
    assert q.empty() is True
    assert q.peek() is None
    assert q.pop() is None

    q.push(7)
    assert q.empty() is False
    assert q.peek() == 7
    assert q.pop() == 7
    assert q.empty() is True
    assert q.peek() is None
    assert q.pop() is None


def test_my_queue_interleaved_transfers_and_falsy_values() -> None:
    q = MyQueue()
    q.push(None)
    q.push(0)
    q.push(-1)

    # First peek/pop transfers stack1 -> stack2
    assert q.peek() is None
    assert q.pop() is None

    # Push while stack2 is non-empty; stack2 must drain before stack1 transfers again
    q.push(10)
    q.push(20)
    assert q.peek() == 0
    assert q.pop() == 0
    assert q.pop() == -1
    assert q.empty() is False

    # Now stack2 is empty; next peek/pop transfers [10, 20]
    assert q.peek() == 10
    assert q.pop() == 10
    assert q.pop() == 20
    assert q.empty() is True
    assert q.pop() is None


def test_my_queue_randomized_against_deque() -> None:
    rng = random.Random(2026)

    for _ in range(50):
        q = MyQueue()
        ref: deque[int | None] = deque()

        for _ in range(200):
            op = rng.choices(["push", "pop", "peek", "empty"], weights=[45, 30, 15, 10])[0]
            if op == "push":
                val = None if rng.random() < 0.1 else rng.randint(-100, 100)
                q.push(val)
                ref.append(val)
            elif op == "pop":
                expected = ref.popleft() if ref else None
                assert q.pop() == expected
            elif op == "peek":
                expected = ref[0] if ref else None
                assert q.peek() == expected
            else:
                assert q.empty() is (len(ref) == 0)

        while ref:
            assert q.pop() == ref.popleft()
        assert q.empty() is True


# ---------------------------------------------------------------------------
# sliding_window_maximum
# ---------------------------------------------------------------------------


def test_sliding_window_maximum_edge_cases() -> None:
    assert queue_mod.sliding_window_maximum([], 3) == []
    assert queue_mod.sliding_window_maximum([], 0) == []
    assert queue_mod.sliding_window_maximum([1, 2, 3], 0) == []
    assert queue_mod.sliding_window_maximum([1, 2, 3], -2) == []
    assert queue_mod.sliding_window_maximum([1, 2, 3], 4) == []

    # k = 1 returns original array
    assert queue_mod.sliding_window_maximum([5], 1) == [5]
    assert queue_mod.sliding_window_maximum([3, -1, 4, 1, 5], 1) == [3, -1, 4, 1, 5]

    # k = len(nums) returns single global max
    assert queue_mod.sliding_window_maximum([3, -1, 4, 1, 5], 5) == [5]
    assert queue_mod.sliding_window_maximum([-9, -3, -7], 3) == [-3]


def test_sliding_window_maximum_patterns() -> None:
    # Strictly increasing
    assert queue_mod.sliding_window_maximum([1, 2, 3, 4, 5], 3) == [3, 4, 5]
    # Strictly decreasing
    assert queue_mod.sliding_window_maximum([5, 4, 3, 2, 1], 3) == [5, 4, 3]
    # All equal
    assert queue_mod.sliding_window_maximum([7, 7, 7, 7], 2) == [7, 7, 7]
    # Negative values
    assert queue_mod.sliding_window_maximum([-5, -2, -8, -1, -3], 2) == [-2, -2, -1, -1]
    # Duplicates and standard LeetCode 239 example
    assert queue_mod.sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert queue_mod.sliding_window_maximum([1, 3, 1, 2, 0, 5], 3) == [3, 3, 2, 5]


def test_sliding_window_maximum_randomized_against_brute_force() -> None:
    rng = random.Random(2026)

    for _ in range(300):
        n = rng.randint(1, 60)
        nums = [rng.randint(-100, 100) for _ in range(n)]
        k = rng.randint(1, n)
        assert queue_mod.sliding_window_maximum(nums, k) == _brute_sliding_window_maximum(nums, k)


# ---------------------------------------------------------------------------
# design_hit_counter
# ---------------------------------------------------------------------------


def test_hit_counter_empty_and_boundary_expiry() -> None:
    hc = HitCounter()
    assert hc.get_hits(1) == 0
    assert hc.get_hits(300) == 0
    assert hc.get_hits(1000) == 0

    hc.hit(1)
    hc.hit(2)
    hc.hit(3)
    assert hc.get_hits(3) == 3
    assert hc.get_hits(300) == 3  # hit(1) is at [300 - 299, 300] = [1, 300]
    assert hc.get_hits(301) == 2  # hit(1) expired; hit(2) and hit(3) remain
    assert hc.get_hits(302) == 1  # hit(2) expired
    assert hc.get_hits(303) == 0  # hit(3) expired


def test_hit_counter_same_timestamp_and_large_jumps() -> None:
    hc = HitCounter()
    for _ in range(5):
        hc.hit(10)
    assert hc.get_hits(10) == 5
    assert hc.get_hits(309) == 5
    assert hc.get_hits(310) == 0

    hc.hit(1000)
    hc.hit(1000)
    assert hc.get_hits(1_000_000) == 0
    hc.hit(1_000_000)
    assert hc.get_hits(1_000_000) == 1


def test_hit_counter_randomized_against_list_oracle() -> None:
    rng = random.Random(2026)

    for _ in range(60):
        hc = HitCounter()
        hits: list[int] = []
        t = 1

        for _ in range(150):
            # Monotonic timestamps with occasional ties and large jumps
            if rng.random() < 0.2:
                pass
            elif rng.random() < 0.08:
                t += rng.randint(250, 600)
            else:
                t += rng.randint(1, 30)

            if rng.random() < 0.6:
                hc.hit(t)
                hits.append(t)
            else:
                expected = sum(1 for h in hits if t - 300 < h <= t)
                assert hc.get_hits(t) == expected


# ---------------------------------------------------------------------------
# task_scheduler
# ---------------------------------------------------------------------------


def test_task_scheduler_edge_cases_and_patterns() -> None:
    assert queue_mod.task_scheduler([], 0) == 0
    assert queue_mod.task_scheduler([], 2) == 0
    assert queue_mod.task_scheduler(["A"], 0) == 1
    assert queue_mod.task_scheduler(["A"], 5) == 1

    # n = 0 (no cooldown) always equals len(tasks)
    assert queue_mod.task_scheduler(["A", "A", "A", "B", "B", "B"], 0) == 6

    # Dominant tasks creating idle slots
    assert queue_mod.task_scheduler(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert (
        queue_mod.task_scheduler(["A", "A", "A", "A", "A", "A", "B", "C", "D", "E", "F", "G"], 2)
        == 16
    )

    # Multiple tasks tied for max frequency
    assert queue_mod.task_scheduler(["A", "A", "B", "B", "C", "C"], 2) == 6
    assert queue_mod.task_scheduler(["A", "A", "B", "B", "C", "C"], 3) == 7

    # Non-idle packed schedule where remaining tasks fill all cooldown gaps
    assert queue_mod.task_scheduler(["A", "A", "A", "B", "B", "B", "C", "C", "D", "D"], 2) == 10


def test_task_scheduler_randomized_against_formula_oracle() -> None:
    rng = random.Random(2026)
    alphabet = "ABCDEFGHIJ"

    for _ in range(300):
        length = rng.randint(0, 60)
        num_kinds = rng.randint(1, len(alphabet))
        tasks = [rng.choice(alphabet[:num_kinds]) for _ in range(length)]
        n = rng.randint(0, 8)
        assert queue_mod.task_scheduler(tasks, n) == _oracle_task_scheduler(tasks, n)
