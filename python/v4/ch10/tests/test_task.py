"""Acceptance tests for the chapter 4.10 task: mesh sections."""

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

CUBE_V = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
          (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]  # fmt: skip
QUADS = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
         (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]  # fmt: skip
CUBE_F = [t for a, b, c, d in QUADS for t in ((a, b, c), (a, c, d))]
OCTA_V = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0),
          (0, 0, 1), (0, 0, -1)]  # fmt: skip
OCTA_F = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4),
          (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]  # fmt: skip


def torus(R=3.0, r=1.0, nu=24, nv=12):
    verts = []
    for i in range(nu):
        u = 2 * math.pi * i / nu
        for j in range(nv):
            v = 2 * math.pi * j / nv
            w = R + r * math.cos(v)
            z = 0.0 if j % (nv // 2) == 0 else r * math.sin(v)  # exact
            verts.append((w * math.cos(u), w * math.sin(u), z))
    faces = []
    for i in range(nu):
        for j in range(nv):
            a = i * nv + j
            b = ((i + 1) % nu) * nv + j
            c = ((i + 1) % nu) * nv + (j + 1) % nv
            d = i * nv + (j + 1) % nv
            faces += [(a, b, c), (a, c, d)]
    return verts, faces


def area_along(loop, n):
    s = [0.0, 0.0, 0.0]
    for p, q in zip(loop, loop[1:] + loop[:1]):
        s[0] += p[1] * q[2] - p[2] * q[1]
        s[1] += p[2] * q[0] - p[0] * q[2]
        s[2] += p[0] * q[1] - p[1] * q[0]
    size = math.sqrt(sum(c * c for c in n))
    return sum(a * b for a, b in zip(s, n)) / (2 * size)


def rotate(p, ax, ay):
    x, y, z = p
    y, z = (
        y * math.cos(ax) - z * math.sin(ax),
        y * math.sin(ax) + z * math.cos(ax),
    )
    x, z = (
        x * math.cos(ay) + z * math.sin(ay),
        -x * math.sin(ay) + z * math.cos(ay),
    )
    return (x, y, z)


def test_cube_cut_in_the_middle():
    loops = task.section(CUBE_V, CUBE_F, (0, 0, 0.5), (0, 0, 1))
    assert len(loops) == 1
    assert abs(area_along(loops[0], (0, 0, 1)) - 1) < 1e-12


def test_plane_that_misses_gives_nothing():
    assert task.section(CUBE_V, CUBE_F, (0, 0, 5), (0, 0, 1)) == []


def test_plane_through_vertices_of_an_octahedron():
    loops = task.section(OCTA_V, OCTA_F, (0, 0, 0), (0, 0, 1))
    assert len(loops) == 1 and len(loops[0]) == 4
    assert abs(area_along(loops[0], (0, 0, 1)) - 2) < 1e-12


def test_reversed_normal_reverses_the_loop():
    up = task.section(CUBE_V, CUBE_F, (0, 0, 0.3), (0, 0, 1))
    down = task.section(CUBE_V, CUBE_F, (0, 0, 0.3), (0, 0, -1))
    assert abs(area_along(down[0], (0, 0, -1)) - 1) < 1e-12
    assert sorted(up[0]) == sorted(down[0])


def test_torus_gives_an_outer_loop_and_a_hole():
    verts, faces = torus()
    loops = task.section(verts, faces, (0, 0, 0.3), (0, 0, 1))
    areas = sorted(area_along(lp, (0, 0, 1)) for lp in loops)
    assert len(loops) == 2 and areas[0] < 0 < areas[1]


def test_torus_cut_through_its_vertices():
    verts, faces = torus()
    loops = task.section(verts, faces, (0, 0, 0), (0, 0, 1))
    assert len(loops) == 2 and all(len(lp) == 24 for lp in loops)
    areas = sorted(area_along(lp, (0, 0, 1)) for lp in loops)
    k = 0.5 * 24 * math.sin(2 * math.pi / 24)
    assert (
        abs(areas[0] + k * 4) < 1e-9 and abs(areas[1] - k * 16) < 1e-9
    )


def test_two_boxes_give_two_loops():
    far = [(x + 3, y, z) for x, y, z in CUBE_V]
    faces = CUBE_F + [tuple(i + 8 for i in f) for f in CUBE_F]
    loops = task.section(CUBE_V + far, faces, (0, 0, 0.5), (0, 0, 1))
    assert len(loops) == 2
    assert loops[0][0][0] < loops[1][0][0]


def test_rotated_cube_and_plane():
    rng = random.Random(101)
    for _ in range(20):
        ax, ay = rng.uniform(0, 3), rng.uniform(0, 3)
        verts = [rotate(p, ax, ay) for p in CUBE_V]
        n = rotate((0, 0, 1), ax, ay)
        o = rotate((0.5, 0.5, rng.uniform(0.1, 0.9)), ax, ay)
        loops = task.section(verts, CUBE_F, o, n)
        assert len(loops) == 1
        assert abs(area_along(loops[0], n) - 1) < 1e-9


def test_points_lie_on_the_plane():
    verts, faces = torus()
    o, n = (0.2, -0.1, 0.4), (0.3, 0.2, 1.0)
    for loop in task.section(verts, faces, o, n):
        for p in loop:
            d = sum((a - b) * c for a, b, c in zip(p, o, n))
            assert abs(d) < 1e-9


def test_loops_start_at_their_smallest_point_and_are_sorted():
    verts, faces = torus()
    loops = task.section(verts, faces, (0, 0, 0.3), (0, 0, 1))
    for lp in loops:
        assert lp[0] == min(lp) and len(set(lp)) == len(lp)
    assert loops == sorted(loops, key=lambda lp: lp[0])


def test_points_are_tuples_of_floats():
    loops = task.section(CUBE_V, CUBE_F, (0, 0, 0.5), (0, 0, 1))
    assert all(
        isinstance(p, tuple) and all(isinstance(c, float) for c in p)
        for p in loops[0]
    )


def test_inputs_untouched():
    verts = [list(p) for p in CUBE_V]
    faces = [list(f) for f in CUBE_F]
    keep = copy.deepcopy((verts, faces))
    task.section(verts, faces, [0, 0, 0.5], [0, 0, 1])
    assert (verts, faces) == keep
