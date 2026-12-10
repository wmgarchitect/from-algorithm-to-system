"""Acceptance tests for the chapter 4.5 task: curvature and panels."""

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


def sphere(u, v, r=5.0):
    return (
        r * math.cos(v) * math.cos(u),
        r * math.cos(v) * math.sin(u),
        r * math.sin(v),
    )


def cylinder(u, v, r=5.0):
    return (r * math.cos(u), r * math.sin(u), v)


def saddle(u, v):
    return (u, v, u * v)


def wavy(u, v):
    return (u, v, math.sin(u) * math.cos(v))


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def check_frame(S, u, v, k1, d1, k2, d2):
    h = 1e-5
    su = [(a - b) / (2 * h) for a, b in zip(S(u + h, v), S(u - h, v))]
    sv = [(a - b) / (2 * h) for a, b in zip(S(u, v + h), S(u, v - h))]
    n = (
        su[1] * sv[2] - su[2] * sv[1],
        su[2] * sv[0] - su[0] * sv[2],
        su[0] * sv[1] - su[1] * sv[0],
    )
    assert k1 >= k2
    for d in (d1, d2):
        assert abs(dot(d, d) - 1) < 1e-9
        assert abs(dot(d, n)) < 1e-6 * math.sqrt(dot(n, n))
    assert abs(dot(d1, d2)) < 1e-6


def test_sphere():
    k1, d1, k2, d2 = task.principal_directions(sphere, 0.7, 0.3)
    assert abs(abs(k1) - 0.2) < 1e-5 and abs(abs(k2) - 0.2) < 1e-5
    check_frame(sphere, 0.7, 0.3, k1, d1, k2, d2)


def test_cylinder():
    k1, d1, k2, d2 = task.principal_directions(cylinder, 0.4, 2.0)
    ks = sorted([abs(k1), abs(k2)])
    assert abs(ks[0]) < 1e-6 and abs(ks[1] - 0.2) < 1e-5
    flat_dir = d1 if abs(k1) < abs(k2) else d2
    bent_dir = d2 if abs(k1) < abs(k2) else d1
    assert abs(abs(flat_dir[2]) - 1) < 1e-6  # along the axis
    assert abs(bent_dir[2]) < 1e-6  # around it


def test_saddle_at_its_centre():
    k1, d1, k2, d2 = task.principal_directions(saddle, 0.0, 0.0)
    assert abs(k1 - 1) < 1e-6 and abs(k2 + 1) < 1e-6
    r = 1 / math.sqrt(2)
    assert abs(abs(dot(d1, (r, r, 0))) - 1) < 1e-6
    assert abs(abs(dot(d2, (r, -r, 0))) - 1) < 1e-6


def test_curvature_does_not_depend_on_parameterisation():
    def stretched(u, v):
        return saddle(3 * u, 0.5 * v)

    k1, _, k2, _ = task.principal_directions(saddle, 0.3, -0.2)
    s1, _, s2, _ = task.principal_directions(stretched, 0.1, -0.4)
    assert abs(k1 - s1) < 1e-5 and abs(k2 - s2) < 1e-5


def test_random_points_give_orthonormal_tangent_directions():
    rng = random.Random(51)
    for _ in range(100):
        u, v = rng.uniform(-2, 2), rng.uniform(-2, 2)
        k1, d1, k2, d2 = task.principal_directions(wavy, u, v)
        check_frame(wavy, u, v, k1, d1, k2, d2)


def test_product_and_mean_match_gaussian_and_mean_curvature():
    # z = f(x, y): K and H from the classical formulas
    rng = random.Random(52)
    for _ in range(50):
        x, y = rng.uniform(-2, 2), rng.uniform(-2, 2)
        fx, fy = math.cos(x) * math.cos(y), -math.sin(x) * math.sin(y)
        fxx = -math.sin(x) * math.cos(y)
        fyy = -math.sin(x) * math.cos(y)
        fxy = -math.cos(x) * math.sin(y)
        g = 1 + fx * fx + fy * fy
        K = (fxx * fyy - fxy * fxy) / g**2
        H = (
            (1 + fy * fy) * fxx
            - 2 * fx * fy * fxy
            + (1 + fx * fx) * fyy
        ) / (2 * g**1.5)
        k1, _, k2, _ = task.principal_directions(wavy, x, y)
        assert abs(k1 * k2 - K) < 1e-5
        assert abs((k1 + k2) / 2 - H) < 1e-5


def test_classify_flat_including_the_limit():
    assert task.classify(0.001, -0.002, 100) == "flat"
    assert task.classify(0.01, -0.01, 100) == "flat"
    assert task.classify(0.0, 0.0, 100) == "flat"


def test_classify_single_curved():
    assert task.classify(0.2, 0.0, 50) == "single"
    assert task.classify(0.0, -0.2, 50) == "single"
    assert task.classify(0.005, -0.3, 50) == "single"


def test_classify_double_curved():
    assert task.classify(0.2, 0.2, 50) == "synclastic"
    assert task.classify(-0.1, -0.3, 50) == "synclastic"
    assert task.classify(1.0, -1.0, 50) == "anticlastic"
    assert task.classify(0.3, -0.05, 50) == "anticlastic"


def test_quad_warp_of_flat_and_hypar_panels():
    flat = [(0, 0, 0), (2, 0, 0), (3, 1, 0), (0, 1, 0)]
    assert task.quad_warp(*flat) < 1e-12
    hy = [(0, 0, 0), (1, 0, 0), (1, 1, 1), (0, 1, 0)]
    assert abs(task.quad_warp(*hy) - 1 / math.sqrt(6)) < 1e-12
    big = [tuple(3 * c for c in p) for p in hy]
    assert abs(task.quad_warp(*big) - 3 / math.sqrt(6)) < 1e-12


def test_quad_warp_of_one_lifted_corner_and_rotation():
    for dz in (0.001, 0.01, 0.1):
        q = [(0, 0, 0), (1, 0, 0), (1, 1, dz), (0, 1, 0)]
        want = dz / math.sqrt(4 + 2 * dz * dz)
        assert abs(task.quad_warp(*q) - want) < 1e-12
        assert abs(task.quad_warp(*q[1:], q[0]) - want) < 1e-12


def test_inputs_untouched():
    q = [[0, 0, 0], [1, 0, 0], [1, 1, 0.2], [0, 1, 0]]
    keep = copy.deepcopy(q)
    task.quad_warp(*q)
    assert q == keep
