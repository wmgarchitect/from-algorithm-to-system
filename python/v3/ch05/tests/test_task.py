"""Acceptance tests for the chapter 3.5 task: a room-area report."""

import ast
import copy
import inspect
import os
import random
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def room(name, storey, use, required, area):
    return {
        "name": name,
        "storey": storey,
        "use": use,
        "required": required,
        "area": area,
    }


ROOMS = [
    room("1.01", "L1", "bed", 12.0, 11.2),
    room("1.02", "L1", "bed", 9.0, 9.4),
    room("1.03", "L1", "living", 20.0, None),
    room("2.01", "L2", "bed", 12.0, 10.5),
    room("2.02", "L2", "living", 20.0, 18.3),
    room("2.03", "L2", "bath", 4.5, 4.5),
    room("3.01", "L3", "bed", 9.0, 8.2),
    room("3.02", "L3", "bath", 4.5, None),
]


def test_measured_keeps_order_and_drops_unmeasured():
    names = [r["name"] for r in task.measured(ROOMS)]
    assert names == ["1.01", "1.02", "2.01", "2.02", "2.03", "3.01"]
    assert task.measured([]) == []


def test_with_shortfall_returns_a_copy():
    before = copy.deepcopy(ROOMS[0])
    out = task.with_shortfall(ROOMS[0])
    assert out["short"] == 0.8
    assert ROOMS[0] == before and "short" not in ROOMS[0]
    assert task.with_shortfall(ROOMS[1])["short"] == -0.4


def test_failing():
    out = task.failing(ROOMS)
    assert [(r["name"], r["short"]) for r in out] == [
        ("1.01", 0.8),
        ("2.01", 1.5),
        ("2.02", 1.7),
        ("3.01", 0.8),
    ]
    assert task.failing([ROOMS[5]]) == []


def test_count_by_keeps_first_seen_order():
    out = task.count_by(ROOMS, lambda r: r["use"])
    assert list(out.items()) == [("bed", 4), ("living", 2), ("bath", 2)]
    assert task.count_by([], len) == {}


def test_group_by_lists_are_separate_and_ordered():
    out = task.group_by([1, 2, 3, 4, 5], lambda n: n % 2)
    assert out == {1: [1, 3, 5], 0: [2, 4]}
    assert list(out) == [1, 0]
    out[1].append(99)
    assert out[0] == [2, 4]


def test_total_by_rounds_each_sum():
    out = task.total_by(
        [0.1, 0.2, 0.3, 1.0], lambda x: x < 1, lambda x: x * 10 / 10
    )
    assert out == {True: 0.6, False: 1.0}


def test_worst_orders_by_shortfall_then_name():
    assert task.worst(ROOMS, 3) == [
        ("2.02", 1.7),
        ("2.01", 1.5),
        ("1.01", 0.8),
    ]
    assert task.worst(ROOMS, 1) == [("2.02", 1.7)]


def test_worst_with_fewer_failures_than_asked():
    assert task.worst(ROOMS[:2], 3) == [("1.01", 0.8)]
    assert task.worst([], 3) == []


def test_summary():
    assert task.summary(ROOMS) == {
        "measured": 6,
        "unmeasured": ["1.03", "3.02"],
        "failing": 4,
        "by_storey": {"L1": 1, "L2": 2, "L3": 1},
        "short_by_use": {"bed": 3.1, "living": 1.7},
        "worst": [("2.02", 1.7), ("2.01", 1.5), ("1.01", 0.8)],
    }


def random_rooms(rng, n):
    out = []
    for i in range(n):
        area = None if rng.random() < 0.2 else rng.randint(30, 140) / 10
        out.append(
            room(
                f"R{i:03}",
                rng.choice(["L1", "L2", "L3", "L4"]),
                rng.choice(["bed", "living", "bath", "store"]),
                rng.randint(40, 120) / 10,
                area,
            )
        )
    return out


def test_summary_agrees_with_its_parts_on_random_rooms():
    rng = random.Random(35)
    for _ in range(40):
        rooms = random_rooms(rng, rng.randint(0, 25))
        s = task.summary(rooms)
        fails = task.failing(rooms)
        assert s["measured"] + len(s["unmeasured"]) == len(rooms)
        assert s["failing"] == len(fails)
        assert sum(s["by_storey"].values()) == len(fails)
        assert round(sum(s["short_by_use"].values()), 1) == round(
            sum(r["short"] for r in fails), 1
        )
        assert s["worst"] == task.worst(rooms, 3)


def test_no_function_changes_its_input():
    rooms = random_rooms(random.Random(5), 30)
    before = copy.deepcopy(rooms)
    task.measured(rooms)
    task.failing(rooms)
    task.worst(rooms, 5)
    task.summary(rooms)
    task.count_by(rooms, lambda r: r["use"])
    task.group_by(rooms, lambda r: r["storey"])
    assert rooms == before


def test_no_index_loops():
    tree = ast.parse(inspect.getsource(task))
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and getattr(node.func, "id", None) == "range"
            and node.args
            and isinstance(node.args[0], ast.Call)
            and getattr(node.args[0].func, "id", None) == "len"
        ):
            raise AssertionError(
                f"range(len(...)) on line {node.lineno}"
            )
