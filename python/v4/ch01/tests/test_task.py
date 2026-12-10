"""Acceptance tests for the chapter 4.1 task: panel frames."""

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

S30, C30 = math.sin(math.radians(30)), math.cos(math.radians(30))


def close(a, b, tol=1e-9):
    return all(abs(p - q) <= tol for p, q in zip(a, b, strict=True))


def dist(a, b):
    return math.dist(a, b)


def random_normal(rng, steep=False):
    while True:
        n = [rng.uniform(-1, 1) for _ in range(3)]
        size = math.sqrt(sum(c * c for c in n))
        if size > 0.1 and (not steep or abs(n[2]) / size < 0.95):
            return n


def test_south_wall():
    f = task.frame_from_normal((0, 0, 0), (0, -1, 0))
    assert close(f.x, (1, 0, 0))
    assert close(f.y, (0, 0, 1))
    assert close(f.z, (0, -1, 0))


def test_normal_is_made_unit_and_origin_kept():
    f = task.frame_from_normal([4, 5, 6], [0, -5, 0])
    assert f.origin == (4.0, 5.0, 6.0)
    assert close(f.x, (1, 0, 0))
    assert close(f.y, (0, 0, 1))
    assert close(f.z, (0, -1, 0))


def test_zero_normal_raises():
    with pytest.raises(ValueError):
        task.frame_from_normal((0, 0, 0), (0, 0, 0))


def test_flat_panels():
    up = task.frame_from_normal((0, 0, 0), (0, 0, 2))
    assert close(up.x, (1, 0, 0)) and close(up.y, (0, 1, 0))
    down = task.frame_from_normal((0, 0, 0), (0, 0, -1))
    assert close(down.x, (1, 0, 0)) and close(down.y, (0, -1, 0))


def test_x_horizontal_and_y_up_the_panel():
    rng = random.Random(41)
    for _ in range(300):
        f = task.frame_from_normal((0, 0, 0), random_normal(rng, True))
        assert abs(f.x[2]) <= 1e-9
        assert f.y[2] > 0
        assert task.is_orthonormal(f)


def test_built_frames_are_right_handed():
    rng = random.Random(42)
    for _ in range(300):
        n = random_normal(rng)
        f = task.frame_from_normal((1, 2, 3), n)
        assert task.is_right_handed(f)


def test_is_orthonormal_rejects_bad_axes():
    good = task.Frame((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert task.is_orthonormal(good)
    long_x = good._replace(x=(2.0, 0.0, 0.0))
    assert not task.is_orthonormal(long_x)
    r = 1 / math.sqrt(2)
    skew = good._replace(y=(r, r, 0.0))
    assert not task.is_orthonormal(skew)


def test_is_right_handed_rejects_a_mirror():
    good = task.Frame((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert task.is_right_handed(good)
    assert not task.is_right_handed(good._replace(z=(0.0, 0.0, -1.0)))


def test_to_local_basics():
    f = task.frame_from_normal((3, 1, 2), (1, 1, 0.5))
    assert close(task.to_local(f, f.origin), (0, 0, 0))
    p = tuple(
        f.origin[i] + 2 * f.x[i] + 3 * f.y[i] - f.z[i] for i in range(3)
    )
    assert close(task.to_local(f, p), (2, 3, -1))


def test_round_trip_and_distances():
    rng = random.Random(43)
    for _ in range(200):
        o = [rng.uniform(-50, 50) for _ in range(3)]
        f = task.frame_from_normal(o, random_normal(rng))
        p = [rng.uniform(-50, 50) for _ in range(3)]
        q = [rng.uniform(-50, 50) for _ in range(3)]
        assert close(task.to_world(f, task.to_local(f, p)), p, 1e-9)
        d_local = dist(task.to_local(f, p), task.to_local(f, q))
        assert abs(d_local - dist(p, q)) <= 1e-9


def test_remap_moves_a_panel_layout():
    src = task.frame_from_normal((0, 0, 0), (0, -1, 0))
    dst = task.frame_from_normal((10, 5, 2), (1, 0, 0))
    assert close(task.remap(src.origin, src, dst), dst.origin)
    p = task.to_world(src, (1, 2, 0.5))
    want = tuple(
        dst.origin[i] + dst.x[i] + 2 * dst.y[i] + 0.5 * dst.z[i]
        for i in range(3)
    )
    assert close(task.remap(p, src, dst), want)
    q = (3.0, -1.0, 4.0)
    moved = dist(task.remap(p, src, dst), task.remap(q, src, dst))
    assert abs(moved - dist(p, q)) <= 1e-9


def test_sloping_roof_and_inputs_untouched():
    origin, normal = [2.0, 3.0, 4.0], [0.0, -S30, C30]
    keep = copy.deepcopy((origin, normal))
    f = task.frame_from_normal(origin, normal)
    assert (origin, normal) == keep
    top = task.to_world(f, (0, 3, 0))  # 3 m up the slope
    assert isinstance(top, tuple)
    assert close(top, (2, 3 + 3 * C30, 4 + 3 * S30))
    assert all(isinstance(c, float) for c in f.x + f.y + f.z)
