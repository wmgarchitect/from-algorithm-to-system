"""Acceptance tests for the chapter 4.7 task: regions with holes."""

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

SQ = [(0, 0), (10, 0), (10, 10), (0, 10)]
L = [(0, 0), (24, 0), (24, 10), (10, 10), (10, 30), (0, 30)]


def winding(p, ring):
    w = 0
    for a, b in zip(ring, ring[1:] + ring[:1]):
        c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (
            p[0] - a[0]
        )
        if a[1] <= p[1] < b[1] and c > 0:
            w += 1
        elif b[1] <= p[1] < a[1] and c < 0:
            w -= 1
    return w


def star(rng, n, cx, cy):
    angles = sorted(rng.uniform(0, 2 * math.pi) for _ in range(n))
    return [
        (
            round(cx + rng.uniform(3, 10) * math.cos(t)),
            round(cy + rng.uniform(3, 10) * math.sin(t)),
        )
        for t in angles
    ]


def test_square_inside_and_outside():
    assert task.locate((5, 5), SQ) == "inside"
    assert task.locate((15, 5), SQ) == "outside"
    assert task.locate((-1, -1), SQ) == "outside"


def test_rays_through_vertices():
    diamond = [(0, -2), (2, 0), (0, 2), (-2, 0)]
    assert task.locate((-1, 0), diamond) == "inside"
    assert task.locate((1.5, 0), diamond) == "inside"
    assert task.locate((-3, 0), diamond) == "outside"
    assert task.locate((3, 0), diamond) == "outside"
    assert task.locate((26, 10), L) == "outside"
    assert task.locate((5, 10), L) == "inside"


def test_a_comb_with_many_vertices_on_one_line():
    comb = [(0, 0), (10, 0), (10, 6), (8, 6), (8, 3), (6, 3), (6, 6),
            (4, 6), (4, 3), (2, 3), (2, 6), (0, 6)]  # fmt: skip
    for p in ((1, 3), (5, 3), (9, 3), (1, 2), (5, 4)):
        assert task.locate(p, comb) == "inside", p
    for p in ((-1, 3), (11, 3), (3, 4), (7, 3.5), (-1, 6)):
        assert task.locate(p, comb) == "outside", p


def test_boundary_points():
    for p in ((0, 5), (10, 10), (5, 0), (5, 1e-10), (10, 3)):
        assert task.locate(p, SQ) == "boundary", p
    assert task.locate((5, 1e-6), SQ) == "inside"
    assert task.locate((17, 10), L) == "boundary"


def test_holes():
    hole = [(3, 3), (3, 6), (6, 6), (6, 3)]
    assert task.locate((4, 4), SQ, [hole]) == "outside"
    assert task.locate((3, 4), SQ, [hole]) == "boundary"
    assert task.locate((8, 8), SQ, [hole]) == "inside"
    assert task.locate((1, 3), SQ, [hole]) == "inside"


def test_direction_of_rings_does_not_matter():
    hole = [(3, 3), (3, 6), (6, 6), (6, 3)]
    for p in ((4, 4), (8, 3), (1, 6), (3, 3), (11, 6)):
        want = task.locate(p, SQ, [hole])
        assert task.locate(p, SQ[::-1], [hole[::-1]]) == want


def test_random_polygons_match_winding_number():
    rng = random.Random(71)
    for _ in range(40):
        ring = star(rng, rng.randint(5, 12), 0, 0)
        ys = sorted({y for _, y in ring})
        for _ in range(60):
            p = (rng.randint(-12, 12) + 0.5, rng.choice(ys))
            if task.locate(p, ring) == "boundary":
                continue
            want = "inside" if winding(p, ring) != 0 else "outside"
            assert task.locate(p, ring) == want, (p, ring)


def test_area_with_holes_in_any_direction():
    hole = [(3, 3), (3, 6), (6, 6), (6, 3)]
    assert task.area(SQ) == 100
    assert task.area(SQ, [hole]) == 91
    assert task.area(SQ[::-1], [hole[::-1]]) == 91


def test_area_of_the_l_plate_and_its_core():
    core = [(3, 12), (3, 18), (7, 18), (7, 12)]
    assert task.area(L) == 440
    assert task.area(L, [core]) == 416


def test_centroid_with_an_off_centre_hole():
    hole = [(1, 1), (3, 1), (3, 3), (1, 3)]
    cx, cy = task.centroid(SQ, [hole])
    assert abs(cx - 492 / 96) < 1e-12 and abs(cy - 492 / 96) < 1e-12


def test_centroid_of_a_triangle_in_either_direction():
    tri = [(1, 1), (7, 2), (3, 9)]
    for ring in (tri, tri[::-1]):
        cx, cy = task.centroid(ring)
        assert abs(cx - 11 / 3) < 1e-12 and abs(cy - 4) < 1e-12


def test_inputs_untouched():
    outer = [list(p) for p in L]
    holes = [[[3, 12], [3, 18], [7, 18], [7, 12]]]
    keep = copy.deepcopy((outer, holes))
    task.locate((5, 5), outer, holes)
    task.area(outer, holes)
    task.centroid(outer, holes)
    assert (outer, holes) == keep
