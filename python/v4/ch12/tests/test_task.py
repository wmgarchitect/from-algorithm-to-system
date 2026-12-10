"""Acceptance tests for the chapter 4.12 task: isolines, streamlines."""

import copy
import math
import os
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def same_segments(got, want, tol=1e-12):
    def norm(s):
        a, b = s
        return tuple(sorted([a, b]))

    g, w = sorted(map(norm, got)), sorted(map(norm, want))
    return len(g) == len(w) and all(
        math.dist(p, q) <= tol
        for s, t in zip(g, w)
        for p, q in zip(s, t)
    )


def test_one_corner_above():
    segs = task.marching_squares([[10, 0], [0, 0]], 5)
    assert same_segments(segs, [((0.5, 0.0), (0.0, 0.5))])


def test_crossings_are_interpolated():
    segs = task.marching_squares([[0, 0], [10, 0]], 2.5)
    assert same_segments(segs, [((0.0, 0.25), (0.75, 1.0))])


def test_no_crossing_and_values_equal_to_the_level():
    assert task.marching_squares([[1, 2], [3, 4]], 10) == []
    assert task.marching_squares([[5, 5], [5, 5]], 5) == []


def test_saddle_with_the_middle_above():
    segs = task.marching_squares([[10, 0], [0, 10]], 4)
    want = [((0.6, 0.0), (1.0, 0.4)), ((0.4, 1.0), (0.0, 0.6))]
    assert same_segments(segs, want)


def test_saddle_with_the_middle_below():
    segs = task.marching_squares([[10, 0], [0, 10]], 6)
    want = [((0.0, 0.4), (0.4, 0.0)), ((1.0, 0.6), (0.6, 1.0))]
    assert same_segments(segs, want)


def test_grid_origin_and_spacing():
    segs = task.marching_squares([[10, 0], [0, 0]], 5, 100, 50, 2, 4)
    assert same_segments(segs, [((101.0, 50.0), (100.0, 52.0))])


def test_circle_length():
    n, r = 80, 3.0
    step = 10 / n
    g = [
        [math.hypot(-5 + step * i, -5 + step * j) for i in range(n + 1)]
        for j in range(n + 1)
    ]
    segs = task.marching_squares(g, r, -5, -5, 10 / n, 10 / n)
    length = sum(math.dist(a, b) for a, b in segs)
    assert abs(length - 2 * math.pi * r) / (2 * math.pi * r) < 0.003


def test_endpoints_interpolate_the_level_along_edges():
    g = [[(i * 7 + j * 13) % 11 for i in range(9)] for j in range(9)]
    for a, b in task.marching_squares(g, 4.5):
        for x, y in (a, b):
            if x == int(x):  # on a vertical edge
                j0 = int(y)
                t = y - j0
                v = (
                    g[j0][int(x)] * (1 - t)
                    + g[min(j0 + 1, 8)][int(x)] * t
                )
            else:  # on a horizontal edge
                i0 = int(x)
                t = x - i0
                v = (
                    g[int(y)][i0] * (1 - t)
                    + g[int(y)][min(i0 + 1, 8)] * t
                )
            assert abs(v - 4.5) < 1e-9


def test_saddles_in_a_checkerboard():
    g = [[10 * ((i + j) % 2) for i in range(4)] for j in range(4)]
    for level, wanted in ((4, 0), (6, 10)):
        segs = task.marching_squares(g, level)
        assert len(segs) == 18
        for a, b in segs:  # each segment cuts off one corner
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            ci, cj = round(mx), round(my)
            assert g[cj][ci] == wanted, (level, a, b)


def test_streamline_round_a_swirl():
    path = task.streamline(
        lambda x, y: (-y, x), (5, 0), 2 * math.pi / 200, 200
    )
    assert len(path) == 201 and path[0] == (5.0, 0.0)
    assert math.dist(path[-1], (5, 0)) < 1e-6
    assert all(abs(math.hypot(*p) - 5) < 1e-6 for p in path)


def test_streamline_stops_where_the_air_is_still():
    def field(x, y):
        return (1.0, 0.0) if x < 0.95 else (0.0, 0.0)

    path = task.streamline(field, (0, 0), 0.1, 100)
    assert len(path) < 15 and path[-1][0] >= 0.95


def test_inputs_untouched():
    g = [[0, 1], [2, 3]]
    keep = copy.deepcopy(g)
    task.marching_squares(g, 1.5)
    assert g == keep
