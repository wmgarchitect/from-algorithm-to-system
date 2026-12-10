"""Acceptance tests for the chapter 4.11 task: data trees."""

import copy
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

GRID = {(0, f): [f"p{f}{x}" for x in range(4)] for f in range(3)}


def test_simplify_removes_a_shared_prefix():
    t = {(0, 0, 0): ["a"], (0, 0, 1): ["b"]}
    assert task.simplify(t) == {(0,): ["a"], (1,): ["b"]}
    assert task.simplify(GRID) == {(f,): GRID[(0, f)] for f in range(3)}


def test_simplify_keeps_what_differs_and_the_last_index():
    t = {(0, 0): ["a"], (0, 1): ["b"], (1, 0): ["c"]}
    assert task.simplify(t) == t
    assert task.simplify({(0, 2, 5): ["x"]}) == {(5,): ["x"]}
    assert task.simplify({}) == {}


def test_simplify_with_paths_of_different_depths():
    t = {(0, 1): ["a"], (0, 1, 2): ["b"]}
    assert task.simplify(t) == {(1,): ["a"], (1, 2): ["b"]}


def test_flip_a_rectangular_tree():
    flipped = task.flip_matrix(GRID)
    assert list(flipped) == [(0,), (1,), (2,), (3,)]
    assert flipped[(2,)] == ["p02", "p12", "p22"]
    assert task.flip_matrix(flipped) == {
        (f,): GRID[(0, f)] for f in range(3)
    }


def test_flip_a_ragged_tree_keeps_positions():
    t = {(0,): ["a"], (1,): ["b", "c", "d"], (2,): ["e", "f"]}
    assert task.flip_matrix(t) == {
        (0,): ["a", "b", "e"],
        (1,): [None, "c", "f"],
        (2,): [None, "d", None],
    }


def test_flip_when_the_first_branch_is_the_longest():
    t = {(0,): ["a", "b", "c"], (1,): ["d"]}
    assert task.flip_matrix(t) == {
        (0,): ["a", "d"],
        (1,): ["b", None],
        (2,): ["c", None],
    }


def test_match_longest_list_within_a_branch():
    a, b = {(0,): [1, 2, 3]}, {(0,): [10]}
    assert task.match(a, b, lambda x, y: x + y) == {(0,): [11, 12, 13]}


def test_match_repeats_the_last_branch_of_the_shorter_tree():
    pts = {(f,): [f * 10 + i for i in range(3)] for f in range(3)}
    sizes = {(0,): [1], (1,): [2]}
    out = task.match(pts, sizes, lambda x, y: x * y)
    assert out == {
        (0,): [0, 1, 2],
        (1,): [20, 22, 24],
        (2,): [40, 42, 44],
    }
    out = task.match(sizes, pts, lambda x, y: (x, y))
    assert list(out) == [(0,), (1,), (2,)]


def test_path_map_swaps_indices():
    t = {(0, 1): ["a", "b"], (1, 0): ["c"], (0, 0): ["d"]}
    out = task.path_map(t, "{A;B}", "{B;A}")
    assert out == {(0, 0): ["d"], (0, 1): ["c"], (1, 0): ["a", "b"]}
    assert list(out) == sorted(out)


def test_path_map_with_the_item_index():
    out = task.path_map(GRID, "{A;B}(i)", "{i;B}")
    assert out[(3, 1)] == ["p13"] and len(out) == 12
    out = task.path_map(GRID, "{A;B}(i)", "{i}")
    assert out[(0,)] == ["p00", "p10", "p20"]


def test_path_map_rejects_bad_patterns():
    for src, dst in (("{A;B", "{A}"), ("{A;B}", "{C}"), ("{A}", "{A}"),
                     ("{A;B}", "{i}"), ("{A;A}", "{A}")):  # fmt: skip
        with pytest.raises(ValueError):
            task.path_map(GRID, src, dst)


def test_inputs_untouched():
    t = {(0, 0): [1, 2], (0, 1): [3, 4]}
    keep = copy.deepcopy(t)
    task.simplify(t)
    task.flip_matrix(t)
    task.match(t, t, lambda x, y: x)
    task.path_map(t, "{A;B}(i)", "{B;i}")
    assert t == keep
