"""Acceptance tests for the chapter 4.16 task: repeated panels."""

import copy
import math
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

BASE = [(0, 0, 0), (1.5, 0, 0.02), (1.6, 1.2, 0), (0.1, 1.3, 0.05)]


def turn(p, rng):
    """Move p by a random rotation and translation."""
    a, b, c, d = (rng.gauss(0, 1) for _ in range(4))
    n = math.sqrt(a * a + b * b + c * c + d * d)
    a, b, c, d = a / n, b / n, c / n, d / n
    m = [
        [
            a * a + b * b - c * c - d * d,
            2 * (b * c - a * d),
            2 * (b * d + a * c),
        ],
        [
            2 * (b * c + a * d),
            a * a - b * b + c * c - d * d,
            2 * (c * d - a * b),
        ],
        [
            2 * (b * d - a * c),
            2 * (c * d + a * b),
            a * a - b * b - c * c + d * d,
        ],
    ]
    t = [rng.uniform(-50, 50) for _ in range(3)]
    return [
        tuple(
            sum(m[i][k] * x[k] for k in range(3)) + t[i]
            for i in range(3)
        )
        for x in p
    ]


def shift(p, k):
    return list(p[k:]) + list(p[:k])


def test_identical_panels():
    assert task.same_shape(BASE, list(BASE))


def test_moved_and_turned():
    rng = random.Random(1)
    for _ in range(10):
        assert task.same_shape(BASE, turn(BASE, rng))


def test_start_at_another_corner():
    for k in (1, 2, 3):
        assert task.same_shape(BASE, shift(BASE, k))


def test_listed_the_other_way_round():
    assert task.same_shape(BASE, list(reversed(BASE)))
    assert task.same_shape(BASE, shift(list(reversed(BASE)), 1))


def test_mirror_copy_is_the_same_type():
    mirror = [(-x, y, z) for x, y, z in BASE]
    assert task.same_shape(BASE, mirror)


def test_a_different_panel():
    other = list(BASE)
    other[2] = (1.6, 1.205, 0)
    assert not task.same_shape(BASE, other)


def test_diagonals_matter():
    square = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    s = math.sin(math.radians(80))
    c = math.cos(math.radians(80))
    rhombus = [(0, 0, 0), (1, 0, 0), (1 + c, s, 0), (c, s, 0)]
    assert not task.same_shape(square, rhombus)


def test_tolerance():
    other = [
        (x + 0.0005 * (i == 1), y, z)
        for i, (x, y, z) in enumerate(BASE)
    ]
    assert task.same_shape(BASE, other, tol=0.001)
    assert not task.same_shape(BASE, other, tol=0.0001)


def test_group_of_identical_ring():
    ring = []
    for k in range(12):
        t = 2 * math.pi * k / 12
        ring.append(
            [
                (r * math.cos(t + dt), r * math.sin(t + dt), z)
                for r, dt, z in (
                    (10, 0, 0),
                    (10, 0.5, 0),
                    (9, 0.5, 2),
                    (9, 0, 2),
                )
            ]
        )
    types, reps = task.group(ring)
    assert types == [0] * 12 and reps == [0]


def test_group_whatever_the_corner_order():
    rng = random.Random(7)
    bases = [
        BASE,
        [(0, 0, 0), (1.5, 0, 0), (1.5, 1.5, 0.1), (0, 1.5, 0)],
        [(0, 0, 0), (2, 0, 0.03), (1.9, 1, 0), (0.2, 0.9, 0)],
    ]
    panels, truth = [], []
    for _ in range(30):
        b = rng.randrange(3)
        p = turn(bases[b], rng)
        if rng.random() < 0.5:
            p = list(reversed(p))
        panels.append(shift(p, rng.randrange(4)))
        truth.append(b)
    types, reps = task.group(panels)
    assert len(reps) == len(set(truth))
    for i in range(30):
        for j in range(30):
            assert (types[i] == types[j]) == (truth[i] == truth[j])


def test_group_numbering_and_inputs_unchanged():
    rng = random.Random(3)
    other = [(0, 0, 0), (1, 0, 0), (1, 2, 0), (0, 2, 0)]
    panels = [
        turn(BASE, rng),
        other,
        turn(BASE, rng),
        other,
        [(0, 0, 0), (3, 0, 0), (3, 1, 0), (0, 1, 0)],
    ]
    before = copy.deepcopy(panels)
    types, reps = task.group(panels)
    assert types == [0, 1, 0, 1, 2] and reps == [0, 1, 4]
    assert panels == before


def test_bad_input():
    with pytest.raises(ValueError):
        task.same_shape(BASE, BASE, tol=-1)
    with pytest.raises(ValueError):
        task.group([BASE], tol=-0.1)
    with pytest.raises(ValueError):
        task.same_shape(BASE, BASE[:3])
