"""Acceptance tests for the chapter 2.15 task: schedule."""

import copy
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
schedule = task.schedule

TASKS = [
    "excavate",
    "footings",
    "slab",
    "frame",
    "roof",
    "facade",
    "fit-out",
    "services",
]
BEFORE = [
    ("excavate", "footings"),
    ("footings", "slab"),
    ("slab", "frame"),
    ("frame", "roof"),
    ("frame", "facade"),
    ("roof", "fit-out"),
    ("facade", "fit-out"),
    ("services", "fit-out"),
]


def respects(order, before):
    pos = {t: i for i, t in enumerate(order)}
    return all(pos[a] < pos[b] for a, b in before)


def test_chain():
    assert schedule(["c", "a", "b"], [("a", "b"), ("b", "c")]) == [
        "a",
        "b",
        "c",
    ]


def test_every_task_once_and_in_order():
    order = schedule(TASKS, BEFORE)
    assert sorted(order) == sorted(TASKS) and respects(order, BEFORE)


def test_construction_order_exactly():
    assert schedule(TASKS, BEFORE) == [
        "excavate",
        "footings",
        "services",
        "slab",
        "frame",
        "facade",
        "roof",
        "fit-out",
    ]


def test_newly_ready_task_can_jump_ahead():
    tasks = ["a", "m", "n", "b"]
    before = [("a", "b")]
    assert schedule(tasks, before) == ["a", "b", "m", "n"]


def test_independent_tasks_alphabetical():
    assert schedule(["z", "y", "x"], []) == ["x", "y", "z"]


def test_duplicate_pairs():
    assert schedule(["a", "b"], [("a", "b"), ("a", "b")]) == ["a", "b"]


def test_cycle_is_reported():
    with pytest.raises(
        ValueError,
        match=r"\['facade', 'fit-out', "
        r"'frame', 'roof'\]",
    ):
        schedule(TASKS, BEFORE + [("fit-out", "frame")])


def test_self_loop_is_a_cycle():
    with pytest.raises(ValueError, match="b"):
        schedule(["a", "b"], [("b", "b")])


def test_unknown_task():
    with pytest.raises(ValueError):
        schedule(["a"], [("a", "ghost")])


def test_empty():
    assert schedule([], []) == []


def test_random_dags_match_the_contract():
    rng = random.Random(8)
    for _ in range(50):
        names = [f"t{i:02d}" for i in range(30)]
        rank = rng.sample(names, len(names))
        before = []
        for _ in range(40):
            i, j = sorted(rng.sample(range(30), 2))
            before.append((rank[i], rank[j]))
        order = schedule(list(names), before)
        assert respects(order, before)
        # the smallest ready task is always taken next
        waits = {t: 0 for t in names}
        for _, b in before:
            waits[b] += 1
        for t in order:
            ready = [x for x in names if waits[x] == 0]
            assert t == min(ready)
            waits[t] = -1
            for a, b in before:
                if a == t:
                    waits[b] -= 1


def test_large_and_unchanged():
    tasks = [f"t{i:05d}" for i in range(50_000)]
    before = [(tasks[i], tasks[i + 1]) for i in range(0, 49_999, 2)]
    t_copy, b_copy = list(tasks), copy.deepcopy(before)
    start = time.perf_counter()
    order = schedule(tasks, before)
    assert len(order) == 50_000 and respects(order, before)
    assert time.perf_counter() - start < 2.0
    assert tasks == t_copy and before == b_copy
