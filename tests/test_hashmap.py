"""Unit and randomized tests for data-structures/hashmap/template.py."""

from __future__ import annotations

import random

from tests._loader import load_module

hm_mod = load_module("data-structures/hashmap/template.py")
HashMap = hm_mod.HashMap


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


class _Collider:
    """Hashable key whose instances all share the same hash to force collisions."""

    def __init__(self, key: int) -> None:
        self.key = key

    def __hash__(self) -> int:
        return 42

    def __eq__(self, other: object) -> bool:
        return isinstance(other, _Collider) and self.key == other.key

    def __repr__(self) -> str:
        return f"_Collider({self.key!r})"


def _canonical_groups(groups: list[list[str]]) -> list[list[str]]:
    return sorted(sorted(group) for group in groups)


# ---------------------------------------------------------------------------
# HashMap
# ---------------------------------------------------------------------------


def test_hashmap_basic_operations_and_defaults() -> None:
    hm = HashMap()
    assert hm.capacity == 16
    assert hm.size == 0
    assert hm.get("missing") is None
    assert hm.contains("missing") is False
    assert hm.remove("missing") is None
    assert hm.size == 0

    # Insert and lookup
    hm.put("alpha", 1)
    hm.put("beta", 2)
    hm.put("gamma", 3)
    assert hm.size == 3
    assert hm.get("alpha") == 1
    assert hm.get("beta") == 2
    assert hm.get("gamma") == 3
    assert hm.contains("alpha") is True
    assert hm.contains("delta") is False

    # Update existing key without increasing size
    hm.put("beta", 20)
    assert hm.size == 3
    assert hm.get("beta") == 20

    # Remove existing key and re-insert
    assert hm.remove("beta") == 20
    assert hm.size == 2
    assert hm.get("beta") is None
    assert hm.contains("beta") is False
    assert hm.remove("beta") is None
    assert hm.size == 2

    hm.put("beta", 200)
    assert hm.size == 3
    assert hm.get("beta") == 200
    assert hm.contains("beta") is True


def test_hashmap_collisions_and_custom_hashable_keys() -> None:
    hm = HashMap(capacity=4)
    k1, k2, k3, k4 = _Collider(1), _Collider(2), _Collider(3), _Collider(4)

    hm.put(k1, "one")
    hm.put(k2, "two")
    hm.put(k3, "three")
    assert hm.size == 3

    # All keys live in the same bucket
    bucket_idx = hm._hash(k1)
    assert len(hm.buckets[bucket_idx]) == 3

    # Lookup and update inside a collision chain
    assert hm.get(k1) == "one"
    assert hm.get(k2) == "two"
    assert hm.get(k3) == "three"
    assert hm.get(k4) is None
    assert hm.contains(k2) is True
    assert hm.contains(k4) is False

    hm.put(_Collider(2), "TWO")
    assert hm.size == 3
    assert hm.get(k2) == "TWO"

    # Remove missing, middle, head, and tail from collision chain
    assert hm.remove(k4) is None
    assert hm.size == 3

    assert hm.remove(k2) == "TWO"
    assert hm.size == 2
    assert hm.get(k2) is None
    assert hm.get(k1) == "one"
    assert hm.get(k3) == "three"

    assert hm.remove(k1) == "one"
    assert hm.remove(k3) == "three"
    assert hm.size == 0
    assert hm.buckets[bucket_idx] == []

    # Re-insert after full chain deletion
    hm.put(k2, "reborn")
    assert hm.size == 1
    assert hm.get(k2) == "reborn"

    # Force collisions across all buckets with many integer keys
    small = HashMap(capacity=4)
    for i in range(32):
        small.put(i, i * 10)
    assert small.size == 32
    for i in range(32):
        assert small.get(i) == i * 10
        assert small.contains(i) is True
    for i in range(0, 32, 2):
        assert small.remove(i) == i * 10
    assert small.size == 16
    for i in range(32):
        if i % 2 == 0:
            assert small.get(i) is None
            assert small.contains(i) is False
        else:
            assert small.get(i) == i * 10


def test_hashmap_randomized_against_dict() -> None:
    rng = random.Random(42)

    for capacity in (1, 4, 8, 16):
        hm = HashMap(capacity=capacity)
        ref: dict[int, int] = {}

        for _ in range(250):
            op = rng.choices(["put", "get", "remove", "contains"], weights=[45, 25, 20, 10])[0]
            key = rng.randint(-15, 15)

            if op == "put":
                val = rng.randint(-100, 100)
                hm.put(key, val)
                ref[key] = val
            elif op == "get":
                assert hm.get(key) == ref.get(key)
            elif op == "remove":
                assert hm.remove(key) == ref.pop(key, None)
            else:
                assert hm.contains(key) is (key in ref)

            assert hm.size == len(ref)

        for key in range(-15, 16):
            assert hm.get(key) == ref.get(key)
            assert hm.contains(key) is (key in ref)


# ---------------------------------------------------------------------------
# two_sum
# ---------------------------------------------------------------------------


def test_two_sum_edge_cases() -> None:
    assert hm_mod.two_sum([], 0) == []
    assert hm_mod.two_sum([5], 5) == []
    assert hm_mod.two_sum([1, 2, 3], 10) == []

    # Zeros and duplicate values
    assert hm_mod.two_sum([0, 4, 3, 0], 0) == [0, 3]
    assert hm_mod.two_sum([3, 3], 6) == [0, 1]

    # Negative numbers
    assert hm_mod.two_sum([-3, 4, 3, 90], 0) == [0, 2]
    assert hm_mod.two_sum([-5, -2, -3, -1], -8) == [0, 2]


def test_two_sum_randomized() -> None:
    rng = random.Random(101)

    for _ in range(250):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
        target = rng.randint(-30, 30)

        expected: list[int] = []
        for j in range(len(nums)):
            for i in range(j):
                if nums[i] + nums[j] == target:
                    expected = [i, j]
                    break
            if expected:
                break

        result = hm_mod.two_sum(nums, target)
        if not expected:
            assert result == []
        else:
            assert len(result) == 2
            i, j = result
            assert 0 <= i < j < len(nums)
            assert nums[i] + nums[j] == target
            assert j == expected[1]


# ---------------------------------------------------------------------------
# contains_duplicate
# ---------------------------------------------------------------------------


def test_contains_duplicate_edge_cases() -> None:
    assert hm_mod.contains_duplicate([]) is False
    assert hm_mod.contains_duplicate([1]) is False
    assert hm_mod.contains_duplicate([1, 2, 3, 4]) is False
    assert hm_mod.contains_duplicate([-1, -2, -3]) is False

    # Duplicates at start, end, and with negatives
    assert hm_mod.contains_duplicate([5, 5, 1, 2]) is True
    assert hm_mod.contains_duplicate([1, 2, 5, 5]) is True
    assert hm_mod.contains_duplicate([5, 1, 2, 5]) is True
    assert hm_mod.contains_duplicate([-1, 0, -1]) is True


def test_contains_duplicate_randomized() -> None:
    rng = random.Random(202)

    for _ in range(250):
        nums = [rng.randint(-15, 15) for _ in range(rng.randint(0, 20))]
        expected = any(
            nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums))
        )
        assert hm_mod.contains_duplicate(nums) is expected


# ---------------------------------------------------------------------------
# group_anagrams
# ---------------------------------------------------------------------------


def test_group_anagrams_edge_cases() -> None:
    assert hm_mod.group_anagrams([]) == []
    assert hm_mod.group_anagrams([""]) == [[""]]
    assert hm_mod.group_anagrams(["", ""]) == [["", ""]]

    assert _canonical_groups(hm_mod.group_anagrams(["a", "b", "a"])) == [["a", "a"], ["b"]]
    assert _canonical_groups(
        hm_mod.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    ) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_group_anagrams_randomized() -> None:
    rng = random.Random(303)
    alphabet = "abcd"

    for _ in range(200):
        strs = [
            "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 4)))
            for _ in range(rng.randint(0, 20))
        ]

        expected_groups: list[list[str]] = []
        for s in strs:
            placed = False
            for group in expected_groups:
                if sorted(group[0]) == sorted(s):
                    group.append(s)
                    placed = True
                    break
            if not placed:
                expected_groups.append([s])

        assert _canonical_groups(hm_mod.group_anagrams(strs)) == _canonical_groups(expected_groups)


# ---------------------------------------------------------------------------
# top_k_frequent
# ---------------------------------------------------------------------------


def test_top_k_frequent_edge_cases() -> None:
    assert hm_mod.top_k_frequent([42], 1) == [42]
    assert hm_mod.top_k_frequent([1, 1, 1, 2, 2, 3], 0) == []
    assert hm_mod.top_k_frequent([1, 1, 1, 2, 2, 3], 1) == [1]
    assert hm_mod.top_k_frequent([1, 1, 1, 2, 2, 3], 3) == [1, 2, 3]
    assert hm_mod.top_k_frequent([-1, -1, -2, -2, -2, 3], 2) == [-2, -1]

    # Ties preserve first-appearance order via Counter.most_common
    assert hm_mod.top_k_frequent([10, 20, 10, 20], 1) == [10]


def test_top_k_frequent_randomized() -> None:
    rng = random.Random(404)

    for _ in range(250):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(0, 30))]
        unique_count = len(set(nums))
        k = rng.randint(0, unique_count)

        counts: dict[int, int] = {}
        first_idx: dict[int, int] = {}
        for idx, num in enumerate(nums):
            counts[num] = counts.get(num, 0) + 1
            if num not in first_idx:
                first_idx[num] = idx

        expected = sorted(counts, key=lambda x: (-counts[x], first_idx[x]))[:k]
        assert hm_mod.top_k_frequent(nums, k) == expected


# ---------------------------------------------------------------------------
# subarray_sum_equals_k
# ---------------------------------------------------------------------------


def test_subarray_sum_equals_k_edge_cases() -> None:
    assert hm_mod.subarray_sum_equals_k([], 0) == 0
    assert hm_mod.subarray_sum_equals_k([], 5) == 0
    assert hm_mod.subarray_sum_equals_k([5], 5) == 1
    assert hm_mod.subarray_sum_equals_k([5], 3) == 0

    # Zeros and overlapping subarrays
    assert hm_mod.subarray_sum_equals_k([0, 0, 0], 0) == 6
    assert hm_mod.subarray_sum_equals_k([1, 1, 1], 2) == 2

    # Negatives and negative k
    assert hm_mod.subarray_sum_equals_k([1, -1, 0], 0) == 3
    assert hm_mod.subarray_sum_equals_k([-1, -1, 1], -2) == 1
    assert hm_mod.subarray_sum_equals_k([3, 4, -7, 1, 3, 3, 1, -4], 7) == 4


def test_subarray_sum_equals_k_randomized() -> None:
    rng = random.Random(505)

    for _ in range(250):
        nums = [rng.randint(-8, 8) for _ in range(rng.randint(0, 25))]
        k = rng.randint(-15, 15)

        expected = 0
        for i in range(len(nums)):
            total = 0
            for j in range(i, len(nums)):
                total += nums[j]
                if total == k:
                    expected += 1

        assert hm_mod.subarray_sum_equals_k(nums, k) == expected


# ---------------------------------------------------------------------------
# longest_consecutive
# ---------------------------------------------------------------------------


def test_longest_consecutive_edge_cases() -> None:
    assert hm_mod.longest_consecutive([]) == 0
    assert hm_mod.longest_consecutive([7]) == 1
    assert hm_mod.longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert hm_mod.longest_consecutive([1, 2, 0, 1]) == 3
    assert hm_mod.longest_consecutive([-5, -4, -3, 10, 11]) == 3
    assert hm_mod.longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_longest_consecutive_randomized() -> None:
    rng = random.Random(606)

    for _ in range(250):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 30))]

        unique_sorted = sorted(set(nums))
        expected = 0
        streak = 0
        for idx, val in enumerate(unique_sorted):
            if idx > 0 and val == unique_sorted[idx - 1] + 1:
                streak += 1
            else:
                streak = 1
            expected = max(expected, streak)

        assert hm_mod.longest_consecutive(nums) == expected
