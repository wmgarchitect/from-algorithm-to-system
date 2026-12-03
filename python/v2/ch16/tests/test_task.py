"""Acceptance tests for the chapter 2.16 task: travel."""

import copy
import math
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
travel = task.travel

STOREY = [
    ("Office", "Corridor", 4.0),
    ("Corridor", "Lobby", 18.0),
    ("Lobby", "Stair", 3.0),
    ("Office", "Meeting", 3.0),
    ("Meeting", "Copy", 3.0),
    ("Copy", "Kitchen", 3.0),
    ("Kitchen", "Stair", 4.0),
]


def walk(step, start):
    route = [start]
    while step[route[-1]] is not None:
        route.append(step[route[-1]])
    return route


def test_line():
    dist, step = travel([("a", "b", 2.0), ("b", "x", 3.0)], ["x"])
    assert dist == {"a": 5.0, "b": 3.0, "x": 0.0}
    assert step == {"a": "b", "b": "x", "x": None}


def test_more_doors_can_be_shorter():
    dist, step = travel(STOREY, ["Stair"])
    assert dist["Office"] == 13.0
    assert walk(step, "Office") == [
        "Office",
        "Meeting",
        "Copy",
        "Kitchen",
        "Stair",
    ]


def test_a_shorter_route_found_later_replaces_an_earlier_one():
    dist, _ = travel(STOREY, ["Stair"])
    assert dist["Corridor"] == 17.0 and dist["Lobby"] == 3.0


def test_nearest_of_two_exits():
    edges = [("A", "r", 10.0), ("r", "B", 4.0)]
    dist, step = travel(edges, ["A", "B"])
    assert dist["r"] == 4.0 and step["r"] == "B"


def test_routes_add_up():
    dist, step = travel(STOREY, ["Stair"])
    lengths = {}
    for a, b, m in STOREY:
        lengths[a, b] = lengths[b, a] = m
    for space in dist:
        route = walk(step, space)
        total = sum(
            lengths[p, q]
            for p, q in zip(route, route[1:], strict=False)
        )
        assert route[-1] == "Stair" and total == dist[space]


def test_unreachable():
    dist, step = travel(STOREY + [("Plant", "Riser", 2.0)], ["Stair"])
    assert dist["Plant"] == math.inf and step["Riser"] is None


def test_parallel_edges_use_the_shorter():
    dist, _ = travel([("r", "x", 9.0), ("x", "r", 2.5)], ["x"])
    assert dist["r"] == 2.5


def test_negative_length():
    with pytest.raises(ValueError):
        travel([("a", "b", -1.0)], ["b"])


def test_isolated_exit_and_zero_lengths():
    dist, step = travel([("a", "b", 0.0)], ["b", "Roof hatch"])
    assert dist == {"a": 0.0, "b": 0.0, "Roof hatch": 0.0}
    assert step["a"] == "b"


def test_random_graphs_against_bellman_ford():
    rng = random.Random(12)
    for _ in range(60):
        nodes = [f"n{i}" for i in range(12)]
        edges = [
            (
                rng.choice(nodes),
                rng.choice(nodes),
                float(rng.randint(1, 20)),
            )
            for _ in range(25)
        ]
        exits = rng.sample(nodes, 2)
        dist, _ = travel(edges, exits)
        best = {n: math.inf for n in dist}
        for e in exits:
            best[e] = 0.0
        for _ in range(len(best)):
            for a, b, m in edges:
                best[a] = min(best[a], best[b] + m)
                best[b] = min(best[b], best[a] + m)
        assert dist == best


def test_large_grid():
    n = 150
    edges = []
    for r in range(n):
        for c in range(n):
            if c + 1 < n:
                edges.append(
                    (f"{r},{c}", f"{r},{c + 1}", 1.0 + (r % 3))
                )
            if r + 1 < n:
                edges.append(
                    (f"{r},{c}", f"{r + 1},{c}", 1.0 + (c % 2))
                )
    start = time.perf_counter()
    dist, _ = travel(edges, ["0,0"])
    assert len(dist) == n * n and dist[f"{n - 1},{n - 1}"] < math.inf
    assert time.perf_counter() - start < 2.0


def test_inputs_unchanged():
    edges, exits = copy.deepcopy(STOREY), ["Stair"]
    travel(edges, exits)
    assert edges == STOREY and exits == ["Stair"]
