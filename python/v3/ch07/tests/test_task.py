"""Acceptance tests for the chapter 3.7 task: an orderings lab."""

import copy
import os
import sys
from collections import Counter
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def racy(found):
    def read(shared, local):
        local["seen"] = shared["n"]

    def write(shared, local):
        shared["n"] = local["seen"] + found

    return [read, write]


def isolated(name, found):
    def count(shared, local):
        local["result"] = found

    def hand_over(shared, local):
        shared[name] = local["result"]

    return [count, hand_over]


def logging(name, k):
    def step(shared, local):
        local["i"] = local.get("i", 0) + 1
        shared["log"].append(f"{name}{local['i']}")

    return [step] * k


def test_count_orderings():
    assert task.count_orderings([2, 2]) == 6
    assert task.count_orderings([2, 2, 2]) == 90
    assert task.count_orderings([3, 1]) == 4
    assert task.count_orderings([]) == 1
    assert task.count_orderings([0, 3]) == 1


def test_interleavings_of_two_pairs():
    assert task.interleavings([2, 2]) == [
        (0, 0, 1, 1),
        (0, 1, 0, 1),
        (0, 1, 1, 0),
        (1, 0, 0, 1),
        (1, 0, 1, 0),
        (1, 1, 0, 0),
    ]


def test_interleavings_are_complete_and_distinct():
    for lengths in [[1], [3, 1], [2, 2, 2], [1, 2, 3], [4, 0, 2]]:
        orders = task.interleavings(lengths)
        assert len(orders) == len(set(orders))
        assert len(orders) == task.count_orderings(lengths)
        want = Counter({i: n for i, n in enumerate(lengths) if n})
        assert all(Counter(o) == want for o in orders)
        assert orders == sorted(orders)


def test_no_steps_at_all():
    assert task.interleavings([]) == [()]
    assert task.interleavings([0, 0]) == [()]


def test_play_runs_steps_in_order():
    tl = [logging("A", 2), logging("B", 1)]
    out = task.play(tl, (1, 0, 0), {"log": []})
    assert out["log"] == ["B1", "A1", "A2"]


def test_play_never_changes_shared():
    shared = {"log": [], "n": 0}
    before = copy.deepcopy(shared)
    task.play([logging("A", 2)], (0, 0), shared)
    task.play([racy(5)], (0, 0), shared)
    assert shared == before


def test_each_timeline_has_its_own_local():
    out = task.play([racy(2), racy(1)], (0, 1, 0, 1), {"n": 0})
    assert out == {"n": 1}
    out = task.play([racy(2), racy(1)], (0, 0, 1, 1), {"n": 0})
    assert out == {"n": 3}


def test_play_rejects_a_wrong_order():
    with pytest.raises(ValueError):
        task.play([racy(1), racy(1)], (0, 0, 1), {"n": 0})
    with pytest.raises(ValueError):
        task.play([racy(1)], (0, 0, 0), {"n": 0})


def test_outcomes_of_a_shared_counter():
    out = task.outcomes([racy(2), racy(1)], {"n": 0}, lambda s: s["n"])
    assert out == Counter({3: 2, 1: 2, 2: 2})
    three = task.outcomes(
        [racy(2), racy(1), racy(4)], {"n": 0}, lambda s: s["n"]
    )
    assert sum(three.values()) == 90 and three[7] == 6


def test_isolation_makes_every_order_right():
    tl = [isolated("A", 2), isolated("B", 1), isolated("C", 4)]
    out = task.outcomes(tl, {}, lambda s: sum(s.values()))
    assert out == Counter({7: 90})
    assert (
        task.failing_orders(tl, {}, lambda s: sum(s.values()) == 7)
        == []
    )


def test_failing_orders():
    bad = task.failing_orders(
        [racy(2), racy(1)], {"n": 0}, lambda s: s["n"] == 3
    )
    assert bad == [
        (0, 1, 0, 1),
        (0, 1, 1, 0),
        (1, 0, 0, 1),
        (1, 0, 1, 0),
    ]


def test_outcomes_start_fresh_every_time():
    tl = [logging("A", 1), logging("B", 2)]
    out = task.outcomes(tl, {"log": []}, lambda s: tuple(s["log"]))
    assert out == Counter(
        {
            ("A1", "B1", "B2"): 1,
            ("B1", "A1", "B2"): 1,
            ("B1", "B2", "A1"): 1,
        }
    )
