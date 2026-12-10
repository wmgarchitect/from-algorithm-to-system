"""Acceptance tests for the chapter 4.3 task: weld and orientation."""

import copy
import math
import os
import random
import sys
from fractions import Fraction
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def brute_weld(points, tol):
    kept, index = [], []
    for p in points:
        p = tuple(float(c) for c in p)
        hits = [k for k, q in enumerate(kept) if math.dist(p, q) <= tol]
        if hits:
            index.append(hits[0])
        else:
            index.append(len(kept))
            kept.append(p)
    return kept, index


def test_orientation_basic_signs():
    assert task.orientation((0, 0), (1, 0), (0, 1)) == 1
    assert task.orientation((0, 0), (0, 1), (1, 0)) == -1
    assert task.orientation((0, 0), (1, 1), (2, 2)) == 0


def test_orientation_is_exact_near_a_line():
    u = 2.0**-53
    q, r = (12.0, 12.0), (24.0, 24.0)
    for i in range(12):
        for j in range(12):
            p = (0.5 + i * u, 0.5 + j * u)
            fp, fq, fr = (tuple(map(Fraction, t)) for t in (p, q, r))
            d = (fq[0] - fp[0]) * (fr[1] - fp[1]) - (fq[1] - fp[1]) * (
                fr[0] - fp[0]
            )
            want = (d > 0) - (d < 0)
            assert task.orientation(p, q, r) == want
            assert task.orientation(q, p, r) == -want


def test_orientation_at_survey_coordinates():
    a = (412_000.1, 4_520_000.3)
    b = (412_000.1 + 2**-10, 4_520_000.3 + 2**-10)
    c = (412_000.1 + 2**-9, 4_520_000.3 + 2**-9)
    assert task.orientation(a, b, c) == 0
    c2 = (c[0], c[1] + 2**-30)
    assert task.orientation(a, b, c2) == 1


def test_weld_empty_and_distinct():
    assert task.weld([], 0.01) == ([], [])
    pts = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
    kept, index = task.weld(pts, 0.01)
    assert kept == [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)]
    assert index == [0, 1, 2]


def test_weld_within_and_outside_tolerance():
    pts = [(0, 0, 0), (0.009, 0, 0), (0.011, 0.02, 0), (0, 0, 0)]
    kept, index = task.weld(pts, 0.01)
    assert index == [0, 0, 1, 0]
    assert len(kept) == 2


def test_weld_across_a_cell_boundary():
    for a, b in ((0.0099, 0.0101), (-0.0001, 0.0001), (0.0199, 0.0201)):
        kept, index = task.weld([(a, 5, 5), (b, 5, 5)], 0.01)
        assert index == [0, 0], (a, b)
    kept, index = task.weld([(1, 0.0299, 2), (1, 0.0301, 2)], 0.01)
    assert index == [0, 0]


def test_weld_compares_with_kept_points_only():
    # b merges into a; c is near b but too far from a, so it is kept
    kept, index = task.weld(
        [(0, 0, 0), (0.008, 0, 0), (0.015, 0, 0)], 0.01
    )
    assert index == [0, 0, 1]
    assert kept[1] == (0.015, 0.0, 0.0)


def test_weld_picks_the_earliest_kept_point():
    pts = [(0, 0, 0), (0.018, 0, 0), (0.009, 0, 0)]
    kept, index = task.weld(pts, 0.01)
    assert index == [0, 1, 0]


def test_weld_rejects_bad_tolerance():
    for tol in (0, -0.01):
        with pytest.raises(ValueError):
            task.weld([(0, 0, 0)], tol)


def test_weld_matches_brute_force_on_random_clusters():
    rng = random.Random(31)
    for _ in range(30):
        centres = [
            [rng.uniform(-1, 1) for _ in range(3)] for _ in range(20)
        ]
        pts = []
        for _ in range(150):
            c = rng.choice(centres)
            pts.append(tuple(v + rng.uniform(-0.02, 0.02) for v in c))
        tol = rng.choice([0.005, 0.01, 0.03])
        assert task.weld(pts, tol) == brute_weld(pts, tol)


def test_weld_inputs_untouched_and_floats():
    pts = [[1, 2, 3], [1, 2, 3.001]]
    keep = copy.deepcopy(pts)
    kept, index = task.weld(pts, 0.01)
    assert pts == keep
    assert kept == [(1.0, 2.0, 3.0)] and index == [0, 0]
    assert all(isinstance(c, float) for c in kept[0])


def test_weld_large_input_is_fast():
    rng = random.Random(32)
    pts = [
        tuple(rng.uniform(0, 100) for _ in range(3))
        for _ in range(40_000)
    ]
    pts += pts[:10_000]
    kept, index = task.weld(pts, 0.001)
    assert len(kept) == 40_000
    assert index[40_000:] == list(range(10_000))
