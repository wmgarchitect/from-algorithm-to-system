"""Acceptance tests for the chapter 4.8 task: Delaunay and gaps."""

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


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull_area(pts):
    p = sorted(set(pts))
    lo, up = [], []
    for q in p:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    h = lo[:-1] + up[:-1]
    return sum(
        cross(h[0], a, b) for a, b in zip(h[1:], h[2:])
    ) / 2, len(h)


def random_points(rng, n):
    return [(rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(n)]


def empty_circles(pts, tris):
    for a, b, c in tris:
        A, B, C = pts[a], pts[b], pts[c]
        for k, P in enumerate(pts):
            if k in (a, b, c):
                continue
            m = [(q[0] - P[0], q[1] - P[1]) for q in (A, B, C)]
            m = [(x, y, x * x + y * y) for x, y in m]
            det = (
                m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
            )
            if det > 1e-6:
                return False
    return True


def grid_best(sites, w, h, step):
    best = 0.0
    for i in range(int(w / step) + 1):
        for j in range(int(h / step) + 1):
            z = (i * step, j * step)
            best = max(best, min(math.dist(z, s) for s in sites))
    return best


def test_one_triangle():
    assert task.delaunay([(0, 0), (4, 0), (1, 3)]) == [(0, 1, 2)]
    assert task.delaunay([(0, 0), (1, 3), (4, 0)]) == [(0, 2, 1)]


def test_square_with_a_centre():
    pts = [(0, 0), (10, 0), (10, 10), (0, 10), (5, 5.2)]
    tris = task.delaunay(pts)
    assert len(tris) == 4 and all(4 in t for t in tris)


def test_degenerate_inputs():
    assert task.delaunay([]) == []
    assert task.delaunay([(0, 0), (1, 1)]) == []
    assert task.delaunay([(0, 0), (1, 1), (2, 2), (5, 5)]) == []


def test_triangles_are_anticlockwise_and_sorted():
    pts = random_points(random.Random(81), 30)
    tris = task.delaunay(pts)
    assert tris == sorted(tris)
    assert all(cross(pts[a], pts[b], pts[c]) > 0 for a, b, c in tris)
    assert all(t[0] == min(t) for t in tris)


def test_circumcircles_are_empty():
    rng = random.Random(82)
    for _ in range(10):
        pts = random_points(rng, 25)
        assert empty_circles(pts, task.delaunay(pts))


def test_triangles_cover_the_convex_hull():
    rng = random.Random(83)
    for _ in range(20):
        pts = random_points(rng, rng.randint(5, 40))
        tris = task.delaunay(pts)
        covered = (
            sum(cross(pts[a], pts[b], pts[c]) for a, b, c in tris) / 2
        )
        assert abs(covered - hull_area(pts)[0]) < 1e-6


def test_triangle_count_is_2n_minus_2_minus_h():
    rng = random.Random(84)
    for _ in range(20):
        pts = random_points(rng, rng.randint(5, 40))
        h = hull_area(pts)[1]
        assert len(task.delaunay(pts)) == 2 * len(pts) - 2 - h


def test_large_input_runs():
    pts = random_points(random.Random(85), 800)
    tris = task.delaunay(pts)
    assert len(tris) == 2 * 800 - 2 - hull_area(pts)[1]


def test_farthest_point_with_one_site():
    (x, y), d = task.farthest_point([(2, 3)], 0, 0, 10, 8)
    assert (x, y) == (10, 8) and abs(d - math.hypot(8, 5)) < 1e-12


def test_farthest_point_with_two_sites_on_the_edge():
    (x, y), d = task.farthest_point([(2, 5), (8, 5)], 0, 0, 10, 10)
    want = grid_best([(2, 5), (8, 5)], 10, 10, 0.01)
    assert d >= want - 1e-9 and abs(d - math.hypot(3, 5)) < 1e-9


def test_farthest_point_against_a_fine_grid():
    rng = random.Random(86)
    for _ in range(10):
        sites = [
            (rng.uniform(0, 40), rng.uniform(0, 25)) for _ in range(8)
        ]
        (x, y), d = task.farthest_point(sites, 0, 0, 40, 25)
        assert 0 <= x <= 40 and 0 <= y <= 25
        assert abs(d - min(math.dist((x, y), s) for s in sites)) < 1e-9
        assert d >= grid_best(sites, 40, 25, 0.25) - 1e-9


def test_inputs_untouched():
    pts = [[0, 0], [4, 0], [1, 3], [3, 3]]
    keep = copy.deepcopy(pts)
    task.delaunay(pts)
    task.farthest_point(pts, 0, 0, 5, 5)
    assert pts == keep
