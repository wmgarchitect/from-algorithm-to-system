"""Acceptance tests for the chapter 4.4 task, judged by openNURBS."""

import copy
import math
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest
import rhino3dm

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

K3 = [0, 0, 0, 0, 1, 2, 3, 3, 3, 3]


def cox(i, p, u, knots):
    if p == 0:
        return 1.0 if knots[i] <= u < knots[i + 1] else 0.0
    a = b = 0.0
    if knots[i + p] > knots[i]:
        a = (
            (u - knots[i])
            / (knots[i + p] - knots[i])
            * cox(i, p - 1, u, knots)
        )
    if knots[i + p + 1] > knots[i + 1]:
        b = (
            (knots[i + p + 1] - u)
            / (knots[i + p + 1] - knots[i + 1])
            * cox(i + 1, p - 1, u, knots)
        )
    return a + b


def random_curve(rng, rational):
    p = rng.randint(1, 5)
    count = rng.randint(p + 1, 10)
    inner = sorted(rng.uniform(0, 10) for _ in range(count - p - 1))
    knots = [0.0] * (p + 1) + inner + [10.0] * (p + 1)
    ctrl = [
        tuple(rng.uniform(-5, 5) for _ in range(3))
        for _ in range(count)
    ]
    w = [rng.uniform(0.5, 2) if rational else 1.0 for _ in range(count)]
    return ctrl, w, p, knots


def rhino(ctrl, w, p, knots):
    c = rhino3dm.NurbsCurve(3, any(x != 1 for x in w), p + 1, len(ctrl))
    for i, (pt, wi) in enumerate(zip(ctrl, w)):
        # Point4d is homogeneous: (x w, y w, z w, w)
        c.Points.SetPoint(
            i, rhino3dm.Point4d(pt[0] * wi, pt[1] * wi, pt[2] * wi, wi)
        )
    for i, k in enumerate(knots[1:-1]):
        c.Knots[i] = k
    assert c.IsValid
    return c


def agree(ctrl, w, p, knots, us):
    c = rhino(ctrl, w, p, knots)
    for u in us:
        q = c.PointAt(u)
        got = task.nurbs_point(ctrl, w, p, knots, u)
        assert math.dist(got, (q.X, q.Y, q.Z)) < 1e-9


def test_find_span_inside():
    assert [task.find_span(K3, 3, u) for u in (0, 0.5, 1, 2.5)] == [
        3,
        3,
        4,
        5,
    ]


def test_find_span_at_the_end_and_at_repeated_knots():
    assert task.find_span(K3, 3, 3) == 5
    k2 = [0, 0, 0, 1, 2, 2, 3, 3, 3]
    assert task.find_span(k2, 2, 2) == 5
    assert task.find_span(k2, 2, 3) == 5


def test_find_span_outside_raises():
    for u in (-0.1, 3.1):
        with pytest.raises(ValueError):
            task.find_span(K3, 3, u)


def test_basis_is_a_partition_of_unity():
    rng = random.Random(41)
    for _ in range(200):
        _, _, p, knots = random_curve(rng, False)
        u = rng.uniform(0, 10)
        nb = task.basis_funs(knots, p, task.find_span(knots, p, u), u)
        assert len(nb) == p + 1
        assert all(v >= -1e-15 for v in nb)
        assert abs(sum(nb) - 1) < 1e-12


def test_basis_matches_cox_de_boor():
    rng = random.Random(42)
    for _ in range(100):
        _, _, p, knots = random_curve(rng, False)
        u = rng.uniform(0, 9.999)
        s = task.find_span(knots, p, u)
        nb = task.basis_funs(knots, p, s, u)
        want = [cox(s - p + j, p, u, knots) for j in range(p + 1)]
        assert all(abs(a - b) < 1e-12 for a, b in zip(nb, want))


def test_cubic_matches_opennurbs():
    ctrl = [
        (0, 0, 0),
        (4, 0, 0),
        (7, 2, 1),
        (8, 6, 0),
        (12, 7, 2),
        (16, 7, 0),
    ]
    agree(ctrl, [1] * 6, 3, K3, [k * 0.01 for k in range(300)])


def test_circle_matches_opennurbs():
    s = math.sqrt(0.5)
    ctrl = [
        (1, 0, 0),
        (1, 1, 0),
        (0, 1, 0),
        (-1, 1, 0),
        (-1, 0, 0),
        (-1, -1, 0),
        (0, -1, 0),
        (1, -1, 0),
        (1, 0, 0),
    ]
    w = [1, s, 1, s, 1, s, 1, s, 1]
    knots = [0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4]
    us = [k * 0.01 for k in range(400)]
    agree(ctrl, w, 2, knots, us)
    for u in us:
        x, y, _ = task.nurbs_point(ctrl, w, 2, knots, u)
        assert abs(math.hypot(x, y) - 1) < 1e-12


def test_random_rational_curves_match_opennurbs():
    rng = random.Random(43)
    for _ in range(60):
        ctrl, w, p, knots = random_curve(rng, True)
        agree(
            ctrl,
            w,
            p,
            knots,
            [rng.uniform(0, 9.999) for _ in range(10)],
        )


def test_curve_starts_and_ends_on_its_control_points():
    rng = random.Random(44)
    for _ in range(50):
        ctrl, w, p, knots = random_curve(rng, True)
        start = task.nurbs_point(ctrl, w, p, knots, 0.0)
        end = task.nurbs_point(ctrl, w, p, knots, 10.0)
        assert math.dist(start, ctrl[0]) < 1e-12
        assert math.dist(end, ctrl[-1]) < 1e-12


def test_divide_by_length_gives_equal_arcs():
    ctrl = [
        (0, 0, 0),
        (4, 0, 0),
        (7, 2, 0),
        (8, 6, 0),
        (12, 7, 0),
        (16, 7, 0),
    ]
    w = [1] * 6
    us = task.divide_by_length(ctrl, w, 3, K3, 1.5)
    assert us[0] == 0
    fine = [3 * k / 20000 for k in range(20001)]
    pts = [task.nurbs_point(ctrl, w, 3, K3, u) for u in fine]
    total = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    assert len(us) == math.floor(total / 1.5) + 1
    for a, b in zip(us, us[1:]):
        seg = [u for u in fine if a <= u <= b]
        sp = [task.nurbs_point(ctrl, w, 3, K3, u) for u in [a, *seg, b]]
        arc = sum(math.dist(x, y) for x, y in zip(sp, sp[1:]))
        assert abs(arc - 1.5) < 2e-3


def test_divide_by_length_edge_cases():
    ctrl = [(0, 0, 0), (10, 0, 0)]
    assert task.divide_by_length(ctrl, [1, 1], 1, [0, 0, 1, 1], 20) == [
        0
    ]
    us = task.divide_by_length(ctrl, [1, 1], 1, [0, 0, 1, 1], 2.5)
    assert [round(u, 9) for u in us] == [0, 0.25, 0.5, 0.75, 1]
    with pytest.raises(ValueError):
        task.divide_by_length(ctrl, [1, 1], 1, [0, 0, 1, 1], 0)


def test_inputs_untouched_and_tuples_of_floats():
    ctrl = [
        [0, 0, 0],
        [4, 0, 0],
        [7, 2, 1],
        [8, 6, 0],
        [12, 7, 2],
        [16, 7, 0],
    ]
    w, knots = [1, 2, 1, 1, 2, 1], list(K3)
    keep = copy.deepcopy((ctrl, w, knots))
    got = task.nurbs_point(ctrl, w, 3, knots, 1.3)
    assert (ctrl, w, knots) == keep
    assert isinstance(got, tuple) and len(got) == 3
    assert all(isinstance(c, float) for c in got)
