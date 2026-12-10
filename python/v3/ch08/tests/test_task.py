"""Acceptance tests for the chapter 3.8 task: a call graph's layers."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

STAIR = {
    "riser_count": [],
    "going_for": [],
    "comfortable": [],
    "design": ["comfortable", "going_for", "riser_count"],
    "flights": [],
    "rise_between": [],
    "describe": [],
    "stair_lines": ["describe", "design", "flights", "rise_between"],
}
DIAMOND = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}


def test_layers_of_the_stair_report():
    lay = task.layers(STAIR)
    assert lay["stair_lines"] == 2 and lay["design"] == 1
    assert lay["riser_count"] == lay["describe"] == 0


def test_layers_take_the_highest_path():
    g = {"top": ["mid", "low"], "mid": ["low"], "low": []}
    assert task.layers(g) == {"top": 2, "mid": 1, "low": 0}


def test_cycles_are_rejected():
    with pytest.raises(ValueError):
        task.layers({"a": ["b"], "b": ["a"]})
    with pytest.raises(ValueError):
        task.layers({"f": ["f"]})


def test_top_level():
    assert task.top_level(STAIR) == ["stair_lines"]
    assert task.top_level({"x": [], "y": []}) == ["x", "y"]


def test_long_arrows():
    assert task.long_arrows(STAIR) == [
        ("stair_lines", "describe", 2),
        ("stair_lines", "flights", 2),
        ("stair_lines", "rise_between", 2),
    ]
    assert task.long_arrows(STAIR, min_gap=3) == []
    assert len(task.long_arrows(STAIR, min_gap=1)) == 7


def test_callers_of():
    assert task.callers_of(STAIR, "riser_count") == {
        "design",
        "stair_lines",
    }
    assert task.callers_of(STAIR, "stair_lines") == set()
    assert task.callers_of(DIAMOND, "d") == {"a", "b", "c"}


def test_test_priority_of_the_stair_report():
    out = task.test_priority(STAIR)
    assert out[:3] == [
        ("comfortable", 2),
        ("going_for", 2),
        ("riser_count", 2),
    ]
    assert out[-1] == ("stair_lines", 0)


def test_test_priority_counts_functions_not_paths():
    assert task.test_priority(DIAMOND) == [
        ("d", 3),
        ("b", 1),
        ("c", 1),
        ("a", 0),
    ]


def test_reuse_cost():
    assert task.reuse_cost(STAIR, "design") == 3
    assert task.reuse_cost(STAIR, "describe") == 0
    assert task.reuse_cost(DIAMOND, "a") == 3


def random_dag(rng, n):
    names = [f"f{i:02}" for i in range(n)]
    return {
        name: sorted(rng.sample(names[i + 1 :], min(3, n - i - 1)))
        for i, name in enumerate(names)
    }


def test_random_graphs_are_consistent():
    rng = random.Random(38)
    for _ in range(30):
        g = random_dag(rng, rng.randint(1, 25))
        lay = task.layers(g)
        for a, cs in g.items():
            assert all(lay[a] > lay[c] for c in cs)
        for name, above in task.test_priority(g):
            assert above == len(task.callers_of(g, name))
            assert not set(g[name]) & task.callers_of(g, name)


def test_wide_diamonds_stay_correct():
    g = {"leaf": []}
    for level in range(12):
        g[f"l{level}a"] = (
            ["leaf"]
            if level == 0
            else [f"l{level - 1}a", f"l{level - 1}b"]
        )
        g[f"l{level}b"] = list(g[f"l{level}a"])
    assert dict(task.test_priority(g))["leaf"] == 24


def test_inputs_are_not_changed():
    g = copy.deepcopy(STAIR)
    task.layers(g)
    task.long_arrows(g)
    task.test_priority(g)
    task.reuse_cost(g, "stair_lines")
    assert g == STAIR
