"""Acceptance tests for the chapter 4.2 task: inverses and normals."""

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

I4 = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def mat(lin, t=(0, 0, 0)):
    rows = [tuple(lin[i]) + (t[i],) for i in range(3)]
    return tuple(rows) + ((0.0, 0.0, 0.0, 1.0),)


def mul(a, b):
    return tuple(
        tuple(
            sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)
        )
        for i in range(4)
    )


def rot(axis, deg):
    n = math.sqrt(sum(c * c for c in axis))
    x, y, z = (c / n for c in axis)
    a = math.radians(deg)
    c, s, t = math.cos(a), math.sin(a), 1 - math.cos(a)
    return mat(
        [
            [t * x * x + c, t * x * y - s * z, t * x * z + s * y],
            [t * x * y + s * z, t * y * y + c, t * y * z - s * x],
            [t * x * z - s * y, t * y * z + s * x, t * z * z + c],
        ]
    )


def scale(sx, sy, sz):
    return mat([[sx, 0, 0], [0, sy, 0], [0, 0, sz]])


def move(dx, dy, dz):
    return mat([[1, 0, 0], [0, 1, 0], [0, 0, 1]], (dx, dy, dz))


def close(a, b, tol=1e-9):
    return all(
        abs(a[i][j] - b[i][j]) <= tol
        for i in range(4)
        for j in range(4)
    )


def vclose(a, b, tol=1e-9):
    return all(abs(p - q) <= tol for p, q in zip(a, b, strict=True))


def vec(m, v):
    return tuple(
        sum(m[i][k] * v[k] for k in range(3)) for i in range(3)
    )


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def unit(v):
    n = math.sqrt(dot(v, v))
    return tuple(c / n for c in v)


def random_affine(rng):
    while True:
        lin = [[rng.uniform(-2, 2) for _ in range(3)] for _ in range(3)]
        (a, b, c), (d, e, f), (g, h, i) = lin
        det = (
            a * (e * i - f * h)
            - b * (d * i - f * g)
            + c * (d * h - e * g)
        )
        if abs(det) > 0.1:
            t = [rng.uniform(-10, 10) for _ in range(3)]
            return mat(lin, t)


def test_inverse_of_identity():
    assert close(task.inverse(I4), I4)


def test_inverse_of_a_move_moves_back():
    assert close(task.inverse(move(4, -2, 7)), move(-4, 2, -7))


def test_inverse_of_a_rotation_turns_back():
    assert close(task.inverse(rot((1, 2, 3), 35)), rot((1, 2, 3), -35))


def test_random_affine_times_inverse_is_identity():
    rng = random.Random(21)
    for _ in range(200):
        m = random_affine(rng)
        inv = task.inverse(m)
        assert close(mul(m, inv), I4, 1e-8)
        assert close(mul(inv, m), I4, 1e-8)


def test_inverse_of_a_chain_is_reversed():
    a, b = rot((0, 0, 1), 30), mul(move(1, 2, 3), scale(2, 3, 4))
    both = mul(b, a)  # a first, then b
    want = mul(task.inverse(a), task.inverse(b))
    assert close(task.inverse(both), want)


def test_singular_and_non_affine_raise():
    with pytest.raises(ValueError):
        task.inverse(scale(1, 1, 0))  # flattens to plan
    bad = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0.5, 1))
    with pytest.raises(ValueError):
        task.inverse(bad)
    with pytest.raises(ValueError):
        task.transform_normal(scale(1, 0, 1), (0, 0, 1))


def test_inputs_untouched_and_result_is_tuples_of_floats():
    m = [list(r) for r in mul(move(1, 2, 3), rot((1, 0, 0), 20))]
    keep = copy.deepcopy(m)
    inv = task.inverse(m)
    assert m == keep
    assert isinstance(inv, tuple) and all(
        isinstance(r, tuple) for r in inv
    )
    assert all(isinstance(c, float) for r in inv for c in r)


def test_normal_under_rotation_and_uniform_scale():
    m = mul(move(5, 5, 5), mul(scale(3, 3, 3), rot((1, 1, 0), 50)))
    n = unit((0.2, -0.4, 1.0))
    want = unit(vec(rot((1, 1, 0), 50), n))
    assert vclose(task.transform_normal(m, n), want)


def test_normal_under_stretch_stays_perpendicular():
    # a 45 degree roof face, stretched twice as long in x
    e1, e2 = (1.0, 0.0, 1.0), (0.0, 1.0, 0.0)
    n = unit(cross(e1, e2))
    m = scale(2, 1, 1)
    got = task.transform_normal(m, n)
    assert vclose(got, unit(cross(vec(m, e1), vec(m, e2))))


def test_normal_under_random_affine_is_unit_and_perpendicular():
    rng = random.Random(22)
    for _ in range(200):
        m = random_affine(rng)
        e1 = [rng.uniform(-1, 1) for _ in range(3)]
        e2 = [rng.uniform(-1, 1) for _ in range(3)]
        if math.sqrt(dot(cross(e1, e2), cross(e1, e2))) < 0.05:
            continue
        got = task.transform_normal(m, unit(cross(e1, e2)))
        assert abs(dot(got, got) - 1) <= 1e-9
        assert abs(dot(got, unit(vec(m, e1)))) <= 1e-9
        assert abs(dot(got, unit(vec(m, e2)))) <= 1e-9


def test_is_rigid_accepts_rotations_and_moves():
    assert task.is_rigid(I4)
    assert task.is_rigid(mul(move(3, -1, 2), rot((2, 1, 5), 73)))


def test_is_rigid_rejects_scale_mirror_and_shear():
    assert not task.is_rigid(scale(2, 2, 2))
    assert not task.is_rigid(scale(-1, 1, 1))  # a mirror
    shear = mat([[1, 0.3, 0], [0, 1, 0], [0, 0, 1]])
    assert not task.is_rigid(shear)
    bad = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0.5, 1))
    assert not task.is_rigid(bad)
