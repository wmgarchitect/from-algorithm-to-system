"""Acceptance tests for the chapter 4.6 task: half-edges."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

CUBE = [
    (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
    (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7),
]  # fmt: skip
RING = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def rev(f):
    return (f[0],) + tuple(reversed(f[1:]))


def consistent(faces):
    seen = set()
    for f in faces:
        for a, b in zip(f, f[1:] + f[:1]):
            if (a, b) in seen:
                return False
            seen.add((a, b))
    return True


def grid(n):
    w = n + 1
    return [
        (i * w + j, i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j)
        for i in range(n)
        for j in range(n)
    ]


def test_one_triangle():
    origin, face, nxt, twin = task.build_half_edges([(0, 1, 2)])
    assert origin == [0, 1, 2] and face == [0, 0, 0]
    assert nxt == [1, 2, 0] and twin == [None, None, None]


def test_two_triangles_share_one_edge():
    origin, face, nxt, twin = task.build_half_edges(
        [(0, 1, 2), (0, 2, 3)]
    )
    assert origin == [0, 1, 2, 0, 2, 3]
    assert twin == [None, None, 3, 2, None, None]


def test_closed_cube_has_all_twins():
    origin, face, nxt, twin = task.build_half_edges(CUBE)
    assert len(origin) == 24 and None not in twin
    for h in range(24):
        assert twin[twin[h]] == h
        assert origin[twin[h]] == origin[nxt[h]]
        assert face[twin[h]] != face[h]


def test_same_direction_twice_raises():
    bad = list(CUBE)
    bad[1] = (7, 6, 5, 4)
    with pytest.raises(ValueError):
        task.build_half_edges(bad)


def test_boundary_of_an_open_box():
    assert task.boundary_loops(CUBE[1:]) == [[0, 1, 2, 3]]
    assert task.boundary_loops(CUBE) == []


def test_boundary_of_a_quad_and_a_ring():
    assert task.boundary_loops([(2, 3, 0, 1)]) == [[0, 1, 2, 3]]
    assert task.boundary_loops(RING) == [[0, 1, 2, 3], [4, 7, 6, 5]]


def test_orient_fixes_a_flipped_face():
    bad = list(CUBE)
    bad[1] = (7, 6, 5, 4)
    fixed = task.orient(bad)
    assert consistent(fixed)
    assert fixed[0] == CUBE[0] and fixed[1] == (7, 4, 5, 6)


def test_orient_keeps_the_lowest_face_of_a_group():
    bad = [CUBE[0]] + [rev(f) for f in CUBE[1:]]
    flipped_first = [rev(CUBE[0])] + CUBE[1:]
    assert task.orient(bad) == CUBE
    out = task.orient(flipped_first)
    assert out[0] == rev(CUBE[0])
    assert out[1:] == [rev(f) for f in CUBE[1:]]
    assert consistent(out)


def test_orient_handles_separate_groups():
    other = [tuple(v + 10 for v in f) for f in CUBE]
    other[3] = rev(other[3])
    out = task.orient(CUBE + other)
    assert out[:6] == CUBE
    assert out[6:] == [tuple(v + 10 for v in f) for f in CUBE]


def test_mobius_strip_is_not_orientable():
    with pytest.raises(ValueError):
        task.orient([(0, 1, 4, 3), (1, 2, 5, 4), (2, 3, 0, 5)])


def test_orient_restores_a_randomly_flipped_grid():
    rng = random.Random(61)
    good = grid(6)
    for _ in range(20):
        bad = [good[0]] + [
            rev(f) if rng.random() < 0.5 else f for f in good[1:]
        ]
        assert task.orient(bad) == good
        task.build_half_edges(task.orient(bad))


def test_inputs_untouched_and_tuples():
    faces = [list(f) for f in CUBE]
    faces[2] = list(rev(CUBE[2]))
    keep = copy.deepcopy(faces)
    out = task.orient(faces)
    task.boundary_loops(out)
    assert faces == keep
    assert all(isinstance(f, tuple) for f in out)
