"""Acceptance tests for the chapter 2.14 task: build_space_graph."""

import copy
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
build_space_graph = task.build_space_graph


def space(guid, name=None):
    return {"guid": guid, "name": name or guid}


def door(guid, a, b):
    return {"guid": guid, "from_space": a, "to_space": b}


SPACES = [space(g) for g in ["s1", "s2", "s3", "s4"]]
DOORS = [door("d1", "s1", "s2"), door("d2", "s2", "s3")]


def test_graph_from_clean_records():
    graph, _ = build_space_graph(SPACES, DOORS)
    assert graph == {
        "s1": ["s2"],
        "s2": ["s1", "s3"],
        "s3": ["s2"],
        "s4": [],
    }


def test_clean_report():
    _, report = build_space_graph(SPACES, DOORS)
    assert report == {
        "unknown_space": [],
        "self_loop": [],
        "parallel_doors": {},
        "isolated": ["s4"],
    }


def test_unknown_space_is_reported_and_left_out():
    graph, report = build_space_graph(
        SPACES, DOORS + [door("d9", "s1", "s99")]
    )
    assert report["unknown_space"] == ["d9"]
    assert graph["s1"] == ["s2"] and "s99" not in graph


def test_self_loop():
    graph, report = build_space_graph(
        SPACES, DOORS + [door("d8", "s3", "s3")]
    )
    assert report["self_loop"] == ["d8"]
    assert graph["s3"] == ["s2"]


def test_parallel_doors_in_opposite_directions():
    doors = DOORS + [door("d5", "s2", "s1")]
    graph, report = build_space_graph(SPACES, doors)
    assert report["parallel_doors"] == {("s1", "s2"): 2}
    assert graph["s1"] == ["s2"]


def test_parallel_doors_key_is_ordered():
    doors = [
        door("a", "s3", "s1"),
        door("b", "s3", "s1"),
        door("c", "s1", "s3"),
    ]
    _, report = build_space_graph(SPACES, doors)
    assert report["parallel_doors"] == {("s1", "s3"): 3}


def test_isolated_spaces():
    _, report = build_space_graph(SPACES, [door("x", "s1", "s1")])
    assert report["isolated"] == ["s1", "s2", "s3", "s4"]


def test_symmetric():
    rng = random.Random(6)
    spaces = [space(f"s{i}") for i in range(60)]
    doors = [
        door(f"d{i}", f"s{rng.randrange(60)}", f"s{rng.randrange(60)}")
        for i in range(150)
    ]
    graph, _ = build_space_graph(spaces, doors)
    for a, nbrs in graph.items():
        assert nbrs == sorted(set(nbrs))
        for b in nbrs:
            assert a in graph[b]


def test_names_need_not_be_unique():
    spaces = [space("g1", "Store"), space("g2", "Store")]
    graph, _ = build_space_graph(spaces, [door("d", "g1", "g2")])
    assert graph == {"g1": ["g2"], "g2": ["g1"]}


def test_inputs_unchanged():
    spaces, doors = copy.deepcopy(SPACES), copy.deepcopy(DOORS)
    build_space_graph(spaces, doors + [door("z", "s4", "s4")])
    assert spaces == SPACES and doors == DOORS


def test_all_problems_together():
    doors = DOORS + [
        door("u", "s9", "s2"),
        door("l", "s1", "s1"),
        door("p", "s3", "s2"),
    ]
    graph, report = build_space_graph(SPACES, doors)
    assert report == {
        "unknown_space": ["u"],
        "self_loop": ["l"],
        "parallel_doors": {("s2", "s3"): 2},
        "isolated": ["s4"],
    }
    assert sum(len(v) for v in graph.values()) == 4


def test_large_model():
    spaces = [space(f"s{i:06d}") for i in range(50_000)]
    doors = [
        door(f"d{i}", f"s{i:06d}", f"s{(i + 1) % 50_000:06d}")
        for i in range(50_000)
    ]
    start = time.perf_counter()
    graph, report = build_space_graph(spaces, doors)
    assert all(len(v) == 2 for v in graph.values())
    assert report["isolated"] == []
    assert time.perf_counter() - start < 2.0
