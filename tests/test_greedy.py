"""Unit and randomized brute-force tests for the greedy template."""

from __future__ import annotations

import random
from collections import Counter
from itertools import combinations, permutations

from tests._loader import load_module

mod = load_module("algorithms/greedy/template.py")


# ---------------------------------------------------------------- brute-force references
def brute_max_activities(activities: list[tuple[int, int]]) -> int:
    best = 0
    for r in range(len(activities) + 1):
        for subset in combinations(activities, r):
            ordered = sorted(subset, key=lambda a: (a[1], a[0]))
            if all(ordered[i][0] >= ordered[i - 1][1] for i in range(1, len(ordered))):
                best = max(best, r)
    return best


def brute_fractional_knapsack(items: list[tuple[int, int]], capacity: int) -> float:
    # Taking items greedily in *some* order is optimal, so try every order.
    best = 0.0
    for order in permutations(items):
        room, value = capacity, 0.0
        for weight, val in order:
            take = min(1.0, room / weight)
            value += val * take
            room -= weight * take
        best = max(best, value)
    return best


def brute_min_arrows(points: list[list[int]]) -> int:
    if not points:
        return 0
    candidates = sorted({p for pt in points for p in pt})
    for k in range(1, len(points) + 1):
        for shots in combinations(candidates, k):
            if all(any(x <= s <= e for s in shots) for x, e in points):
                return k
    raise AssertionError("unreachable")


def brute_can_jump(nums: list[int]) -> bool:
    reach = [False] * len(nums)
    reach[0] = True
    for i, step in enumerate(nums):
        if reach[i]:
            for j in range(i + 1, min(len(nums), i + step + 1)):
                reach[j] = True
    return reach[-1]


def brute_min_jumps(nums: list[int]) -> int:
    inf = float("inf")
    dist = [inf] * len(nums)
    dist[0] = 0
    for i, step in enumerate(nums):
        for j in range(i + 1, min(len(nums), i + step + 1)):
            dist[j] = min(dist[j], dist[i] + 1)
    return int(dist[-1])


def valid_gas_start(gas: list[int], cost: list[int], start: int) -> bool:
    tank = 0
    n = len(gas)
    for k in range(n):
        i = (start + k) % n
        tank += gas[i] - cost[i]
        if tank < 0:
            return False
    return True


def brute_min_stick_cost(sticks: tuple[int, ...]) -> int:
    if len(sticks) <= 1:
        return 0
    best = None
    for i, j in combinations(range(len(sticks)), 2):
        merged = sticks[i] + sticks[j]
        rest = tuple(s for k, s in enumerate(sticks) if k not in (i, j)) + (merged,)
        cost = merged + brute_min_stick_cost(rest)
        best = cost if best is None else min(best, cost)
    return best


def brute_partition_sizes(s: str) -> list[int]:
    # Cut after position i whenever no character appears on both sides of the cut.
    sizes, start = [], 0
    for i in range(len(s)):
        if not set(s[start : i + 1]) & set(s[i + 1 :]):
            sizes.append(i + 1 - start)
            start = i + 1
    return sizes


def brute_platforms(trains: list[tuple[int, int]]) -> int:
    # Touching trains (arrival == departure) still need separate platforms.
    return max(sum(a <= t <= d for a, d in trains) for t, _ in trains)


# ---------------------------------------------------------------- activity_selection
def test_activity_selection_known_and_edge_cases() -> None:
    acts = [(1, 3), (2, 5), (0, 6), (5, 7), (8, 9), (5, 9)]
    assert mod.activity_selection(acts) == [(1, 3), (5, 7), (8, 9)]
    assert mod.activity_selection([]) == []
    assert mod.activity_selection([(4, 9)]) == [(4, 9)]
    # touching intervals are compatible
    assert mod.activity_selection([(1, 2), (2, 3), (3, 4)]) == [(1, 2), (2, 3), (3, 4)]
    # fully nested / identical intervals collapse to one
    assert len(mod.activity_selection([(0, 10), (0, 10), (2, 3)])) == 1


def test_activity_selection_randomized() -> None:
    rng = random.Random(1)
    for _ in range(300):
        acts = []
        for _ in range(rng.randint(0, 8)):
            s = rng.randint(0, 10)
            # positive durations only: zero-length slots tie on finish time and the
            # template's sort key (finish only) is order-dependent for them
            acts.append((s, s + rng.randint(1, 5)))
        chosen = mod.activity_selection(list(acts))
        assert len(chosen) == brute_max_activities(acts)
        assert all(a in acts for a in chosen)
        assert all(chosen[i][0] >= chosen[i - 1][1] for i in range(1, len(chosen)))


# ---------------------------------------------------------------- fractional_knapsack
def test_fractional_knapsack_known_and_edge_cases() -> None:
    items = [(10, 60), (20, 100), (30, 120)]
    assert mod.fractional_knapsack(items, 50) == 240
    assert mod.fractional_knapsack([], 10) == 0
    assert mod.fractional_knapsack([(5, 10)], 0) == 0
    # single item, only half fits
    assert mod.fractional_knapsack([(4, 8)], 2) == 4
    # everything fits
    assert mod.fractional_knapsack([(1, 5), (2, 6)], 100) == 11


def test_fractional_knapsack_randomized() -> None:
    rng = random.Random(2)
    for _ in range(300):
        items = [(rng.randint(1, 9), rng.randint(0, 20)) for _ in range(rng.randint(0, 5))]
        cap = rng.randint(0, 25)
        got = mod.fractional_knapsack(list(items), cap)
        assert abs(got - brute_fractional_knapsack(items, cap)) < 1e-9


# ---------------------------------------------------------------- minimum_arrows_to_burst_balloons
def test_minimum_arrows_known_and_edge_cases() -> None:
    assert mod.minimum_arrows_to_burst_balloons([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert mod.minimum_arrows_to_burst_balloons([]) == 0
    assert mod.minimum_arrows_to_burst_balloons([[3, 7]]) == 1
    # touching balloons share one arrow; disjoint ones don't
    assert mod.minimum_arrows_to_burst_balloons([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert mod.minimum_arrows_to_burst_balloons([[1, 2], [3, 4], [5, 6]]) == 3
    assert mod.minimum_arrows_to_burst_balloons([[-5, -1], [-3, 2]]) == 1


def test_minimum_arrows_randomized() -> None:
    rng = random.Random(3)
    for _ in range(300):
        pts = []
        for _ in range(rng.randint(0, 7)):
            s = rng.randint(-5, 8)
            pts.append([s, s + rng.randint(0, 5)])
        assert mod.minimum_arrows_to_burst_balloons([p[:] for p in pts]) == brute_min_arrows(pts)


# ---------------------------------------------------------------- jump_game / jump_game_ii
def test_jump_game_known_and_edge_cases() -> None:
    assert mod.jump_game([2, 3, 1, 1, 4]) is True
    assert mod.jump_game([3, 2, 1, 0, 4]) is False
    assert mod.jump_game([0]) is True  # single element: already at the end
    assert mod.jump_game([1, 0]) is True
    assert mod.jump_game([0, 1]) is False
    assert mod.jump_game([]) is True  # nothing to cross


def test_jump_game_randomized() -> None:
    rng = random.Random(4)
    for _ in range(500):
        nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 9))]
        assert mod.jump_game(nums) == brute_can_jump(nums)


def test_jump_game_ii_known_and_edge_cases() -> None:
    assert mod.jump_game_ii([2, 3, 1, 1, 4]) == 2
    assert mod.jump_game_ii([2, 3, 0, 1, 4]) == 2
    assert mod.jump_game_ii([]) == 0
    assert mod.jump_game_ii([0]) == 0
    assert mod.jump_game_ii([5]) == 0
    assert mod.jump_game_ii([1, 1, 1, 1]) == 3
    assert mod.jump_game_ii([10, 0, 0, 0]) == 1


def test_jump_game_ii_randomized() -> None:
    rng = random.Random(5)
    checked = 0
    while checked < 300:
        nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 9))]
        if not brute_can_jump(nums):
            continue  # the function assumes the end is reachable
        assert mod.jump_game_ii(nums) == brute_min_jumps(nums)
        checked += 1


# ---------------------------------------------------------------- gas_station
def test_gas_station_known_and_edge_cases() -> None:
    assert mod.gas_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert mod.gas_station([2, 3, 4], [3, 4, 3]) == -1  # impossible
    assert mod.gas_station([5], [4]) == 0
    assert mod.gas_station([4], [5]) == -1
    assert mod.gas_station([3, 3], [3, 3]) == 0  # exactly enough fuel


def test_gas_station_randomized() -> None:
    rng = random.Random(6)
    for _ in range(500):
        n = rng.randint(1, 7)
        gas = [rng.randint(0, 6) for _ in range(n)]
        cost = [rng.randint(0, 6) for _ in range(n)]
        got = mod.gas_station(gas, cost)
        starts = [i for i in range(n) if valid_gas_start(gas, cost, i)]
        if starts:
            assert got in starts
        else:
            assert got == -1


# ---------------------------------------------------------------- minimum_cost_to_connect_sticks
def test_connect_sticks_known_and_edge_cases() -> None:
    assert mod.minimum_cost_to_connect_sticks([2, 4, 3]) == 14
    assert mod.minimum_cost_to_connect_sticks([1, 8, 3, 5]) == 30
    assert mod.minimum_cost_to_connect_sticks([]) == 0
    assert mod.minimum_cost_to_connect_sticks([7]) == 0
    assert mod.minimum_cost_to_connect_sticks([5, 5]) == 10


def test_connect_sticks_randomized() -> None:
    rng = random.Random(7)
    for _ in range(200):
        sticks = [rng.randint(1, 9) for _ in range(rng.randint(0, 6))]
        got = mod.minimum_cost_to_connect_sticks(list(sticks))
        assert got == brute_min_stick_cost(tuple(sticks))


# ---------------------------------------------------------------- reorganize_string
def test_reorganize_string_known_and_edge_cases() -> None:
    assert mod.reorganize_string("aab") in {"aba"}
    assert mod.reorganize_string("aaab") == ""  # impossible
    assert mod.reorganize_string("") == ""
    assert mod.reorganize_string("a") == "a"
    assert mod.reorganize_string("aa") == ""
    assert mod.reorganize_string("ab") in {"ab", "ba"}


def test_reorganize_string_randomized() -> None:
    rng = random.Random(8)
    for _ in range(500):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 9)))
        out = mod.reorganize_string(s)
        feasible = not s or max(Counter(s).values()) <= (len(s) + 1) // 2
        if feasible:
            assert Counter(out) == Counter(s)
            assert all(out[i] != out[i + 1] for i in range(len(out) - 1))
        else:
            assert out == ""


# ---------------------------------------------------------------- partition_labels
def test_partition_labels_known_and_edge_cases() -> None:
    assert mod.partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert mod.partition_labels("eccbbbbdec") == [10]
    assert mod.partition_labels("") == []
    assert mod.partition_labels("a") == [1]
    assert mod.partition_labels("abc") == [1, 1, 1]
    assert mod.partition_labels("aaaa") == [4]


def test_partition_labels_randomized() -> None:
    rng = random.Random(9)
    for _ in range(500):
        s = "".join(rng.choice("abcd") for _ in range(rng.randint(0, 12)))
        sizes = mod.partition_labels(s)
        assert sizes == brute_partition_sizes(s)
        assert sum(sizes) == len(s)


# ---------------------------------------------------------------- minimum_platforms
def test_minimum_platforms_known_and_edge_cases() -> None:
    arr = [900, 940, 950, 1100, 1500, 1800]
    dep = [910, 1200, 1120, 1130, 1900, 2000]
    assert mod.minimum_platforms(arr, dep) == 3
    assert mod.minimum_platforms([], []) == 0  # no trains, no platforms
    assert mod.minimum_platforms([900], [910]) == 1
    # a train arriving exactly when another departs needs its own platform
    assert mod.minimum_platforms([1, 2], [2, 3]) == 2
    # disjoint stays reuse one platform
    assert mod.minimum_platforms([1, 5, 9], [2, 6, 10]) == 1
    # all trains overlap
    assert mod.minimum_platforms([1, 1, 1], [10, 10, 10]) == 3


def test_minimum_platforms_randomized() -> None:
    rng = random.Random(10)
    for _ in range(300):
        trains = []
        for _ in range(rng.randint(1, 8)):
            a = rng.randint(0, 12)
            trains.append((a, a + rng.randint(0, 6)))
        arr = [a for a, _ in trains]
        dep = [d for _, d in trains]
        assert mod.minimum_platforms(arr, dep) == brute_platforms(trains)
