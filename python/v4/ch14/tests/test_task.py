"""Acceptance tests for the chapter 4.14 task: NSGA-II sorting."""

import copy
import math
import os
import random
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def brute_dom(a, b):
    return all(x <= y for x, y in zip(a, b)) and a != b


def test_dominates():
    assert task.dominates((1, 1), (2, 2))
    assert task.dominates((1, 2), (1, 3))
    assert not task.dominates((1, 3), (2, 2))
    assert not task.dominates((2, 2), (2, 2))


def test_fronts_by_hand():
    pts = [(1, 5), (2, 2), (5, 1), (3, 4), (4, 4), (5, 5)]
    assert task.fronts(pts) == [[0, 1, 2], [3], [4], [5]]


def test_fronts_with_ties():
    pts = [(1, 2), (1, 3), (2, 1), (3, 3)]
    assert task.fronts(pts) == [[0, 2], [1], [3]]


def test_fronts_on_a_grid_of_integers():
    pts = [(x, y) for x in range(4) for y in range(4)]
    out = task.fronts(pts)
    assert out[0] == [0]
    assert len(out) == 7  # one front per value of x + y


def test_fronts_partition_and_respect_dominance():
    rng = random.Random(141)
    for _ in range(30):
        pts = [(rng.random(), rng.random()) for _ in range(40)]
        out = task.fronts(pts)
        assert sorted(i for f in out for i in f) == list(range(40))
        for f in out:
            assert not any(
                brute_dom(pts[i], pts[j]) for i in f for j in f
            )
        for a, b in zip(out, out[1:]):
            assert all(
                any(brute_dom(pts[i], pts[j]) for i in a) for j in b
            )


def test_three_objectives_first_front():
    rng = random.Random(142)
    pts = [
        tuple(rng.randint(0, 5) for _ in range(3)) for _ in range(60)
    ]
    want = sorted(
        i
        for i, p in enumerate(pts)
        if not any(brute_dom(q, p) for q in pts)
    )
    assert task.fronts(pts)[0] == want


def test_duplicates_share_a_front():
    pts = [(1, 1), (1, 1), (2, 2)]
    assert task.fronts(pts) == [[0, 1], [2]]


def test_crowding_by_hand():
    pts = [(0, 4), (1, 2), (2, 1), (4, 0)]
    cd = task.crowding(pts, [0, 1, 2, 3])
    assert cd[0] == cd[3] == math.inf
    assert abs(cd[1] - (2 / 4 + 3 / 4)) < 1e-12
    assert abs(cd[2] - (3 / 4 + 2 / 4)) < 1e-12


def test_crowding_with_a_constant_objective():
    pts = [(0, 1), (1, 1), (3, 1)]
    cd = task.crowding(pts, [0, 1, 2])
    assert cd[0] == cd[2] == math.inf and abs(cd[1] - 1.0) < 1e-12


def test_select_fills_whole_fronts_then_by_crowding():
    pts = [(0, 4), (1, 2), (2, 1), (4, 0), (5, 5), (3, 3.5), (1.5, 6)]
    assert task.select(pts, 4) == [0, 1, 2, 3]
    assert task.select(pts, 2) == [0, 3]
    assert task.select(pts, 3) == [0, 1, 3]


def test_select_extremes():
    pts = [(1, 2), (2, 1), (3, 3)]
    assert task.select(pts, 0) == []
    assert task.select(pts, 3) == [0, 1, 2]


def test_inputs_untouched():
    pts = [[1, 2], [2, 1], [3, 3]]
    keep = copy.deepcopy(pts)
    task.fronts(pts)
    task.crowding(pts, [0, 1])
    task.select(pts, 2)
    assert pts == keep
