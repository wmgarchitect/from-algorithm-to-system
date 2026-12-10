"""Acceptance tests for the chapter 4.9 task: a k-d tree."""

import copy
import math
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def brute_nearest(pts, q):
    best = min(range(len(pts)), key=lambda i: (math.dist(pts[i], q), i))
    return best, math.dist(pts[best], q)


def check_nearest(pts, queries):
    tree = task.build(pts)
    for q in queries:
        i, d = task.nearest(tree, q)
        bi, bd = brute_nearest(pts, q)
        assert i == bi and abs(d - bd) <= 1e-9, (q, i, d, bi, bd)


def test_one_point():
    tree = task.build([(3.0, 4.0)])
    i, d = task.nearest(tree, (0, 0))
    assert i == 0 and abs(d - 5) < 1e-12


def test_a_small_set_by_hand():
    tree = task.build([(0, 0), (5, 5), (10, 0)])
    i, d = task.nearest(tree, (6, 4))
    assert i == 1 and abs(d - math.sqrt(2)) < 1e-12


def test_ties_go_to_the_lowest_index():
    assert task.nearest(task.build([(1, 0), (-1, 0)]), (0, 0))[0] == 0
    i, d = task.nearest(task.build([(2, 2), (2, 2), (9, 9)]), (2, 2))
    assert i == 0 and d == 0


def test_random_points_in_metres():
    rng = random.Random(91)
    pts = [
        (rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(2000)
    ]
    qs = [
        (rng.uniform(-10, 110), rng.uniform(-10, 70))
        for _ in range(300)
    ]
    check_nearest(pts, qs)


def test_random_points_in_a_unit_square():
    rng = random.Random(92)
    pts = [(rng.random(), rng.random()) for _ in range(2000)]
    check_nearest(
        pts, [(rng.random(), rng.random()) for _ in range(300)]
    )


def test_random_points_in_3d_at_small_scale():
    rng = random.Random(93)
    pts = [
        tuple(rng.uniform(0, 0.5) for _ in range(3))
        for _ in range(1500)
    ]
    qs = [
        tuple(rng.uniform(0, 0.5) for _ in range(3)) for _ in range(200)
    ]
    check_nearest(pts, qs)


def test_clustered_points_with_duplicates():
    rng = random.Random(94)
    pts = [(float(rng.randint(0, 5)), 1.0) for _ in range(300)]
    pts += [(rng.gauss(50, 1), rng.gauss(50, 1)) for _ in range(300)]
    check_nearest(pts, [(rng.uniform(0, 60), rng.uniform(0, 60))
                        for _ in range(200)])  # fmt: skip


def test_within_matches_brute_force():
    rng = random.Random(95)
    pts = [
        (rng.uniform(0, 50), rng.uniform(0, 50)) for _ in range(1500)
    ]
    tree = task.build(pts)
    for _ in range(100):
        q = (rng.uniform(0, 50), rng.uniform(0, 50))
        r = rng.choice([0.5, 2.0, 7.5])
        want = [i for i, p in enumerate(pts) if math.dist(p, q) <= r]
        assert task.within(tree, q, r) == want


def test_within_includes_the_boundary():
    tree = task.build([(3, 4), (0, 0), (6, 8), (3, 4.000001)])
    assert task.within(tree, (0, 0), 5) == [0, 1]
    assert task.within(tree, (3, 4), 0) == [0]
    assert task.within(tree, (100, 100), 1) == []


def test_large_input_is_fast():
    rng = random.Random(96)
    pts = [
        (rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(20_000)
    ]
    qs = [
        (rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(2_000)
    ]
    start = time.perf_counter()
    tree = task.build(pts)
    for q in qs:
        task.nearest(tree, q)
    assert time.perf_counter() - start < 3.0


def test_inputs_untouched():
    pts = [[1, 2], [3, 4], [5, 6]]
    keep = copy.deepcopy(pts)
    tree = task.build(pts)
    task.nearest(tree, [2, 2])
    task.within(tree, [2, 2], 3)
    assert pts == keep


def test_points_far_outside_the_data():
    rng = random.Random(97)
    pts = [(rng.random(), rng.random()) for _ in range(500)]
    check_nearest(pts, [(rng.uniform(5, 9), rng.uniform(-9, -5))
                        for _ in range(50)])  # fmt: skip
