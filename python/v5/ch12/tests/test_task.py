"""Acceptance tests for the chapter 5.12 task: box overlap, a
sweep for overlapping pairs, and a clash matrix."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import meshes  # noqa: E402
import services  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
UNIT = ((0, 0, 0), (1, 1, 1))
FOUR = {
    "a": ((0, 0, 0), (2, 2, 2)),
    "b": ((1, 1, 1), (3, 3, 3)),
    "c": ((2.5, 0, 0), (4, 2, 2)),
    "d": ((10, 10, 10), (11, 11, 11)),
}


@pytest.fixture(scope="module")
def void():
    """(boxes, group of every name) of the services model."""
    loaded = meshes.load(services.build())
    structure = ("IfcBeam", "IfcColumn", "IfcSlab")
    boxes = {n: (m.low, m.high) for n, m in loaded.items()}
    groups = {
        n: "Structure" if m.kind in structure else m.system
        for n, m in loaded.items()
    }
    return boxes, groups


def test_boxes_that_overlap():
    assert task.overlap(UNIT, ((0.5, 0.5, 0.5), (2, 2, 2)))
    assert task.overlap(((0.5, 0.5, 0.5), (2, 2, 2)), UNIT)
    assert task.overlap(UNIT, ((0.2, 0.2, 0.2), (0.4, 0.4, 0.4)))


def test_boxes_that_only_touch():
    assert not task.overlap(UNIT, ((1, 0, 0), (2, 1, 1)))
    assert not task.overlap(UNIT, ((1, 1, 1), (2, 2, 2)))


def test_all_three_axes_are_needed():
    assert not task.overlap(UNIT, ((0.5, 0.5, 3), (2, 2, 4)))
    assert not task.overlap(UNIT, ((0.5, 3, 0.5), (2, 4, 2)))


def test_tolerance():
    graze = ((0.995, 0, 0), (2, 1, 1))
    assert task.overlap(UNIT, graze)
    assert not task.overlap(UNIT, graze, tol=0.01)
    assert task.overlap(UNIT, graze, tol=0.004)


def test_pairs_of_four_boxes():
    assert task.pairs(FOUR) == [("a", "b"), ("b", "c")]


def test_each_pair_once_and_nothing_with_itself():
    found = task.pairs(FOUR)
    assert len(found) == len(set(found))
    assert all(a < b for a, b in found)
    assert task.pairs({"x": UNIT}) == [] and task.pairs({}) == []


def test_two_boxes_in_the_same_place():
    assert task.pairs({"p": UNIT, "q": UNIT, "r": UNIT}) == [
        ("p", "q"),
        ("p", "r"),
        ("q", "r"),
    ]


def test_pairs_agree_with_trying_every_pair(void):
    boxes, _ = void
    names = sorted(boxes)
    slow = [
        (a, b)
        for i, a in enumerate(names)
        for b in names[i + 1 :]
        if task.overlap(boxes[a], boxes[b], 0.01)
    ]
    assert task.pairs(boxes, 0.01) == slow


def test_between_groups(void):
    boxes, groups = void
    found = task.between(boxes, groups, 0.01)
    assert len(found) == 160
    assert all(groups[a] != groups[b] for a, b in found)


def test_between_groups_without_a_tolerance(void):
    boxes, groups = void
    assert len(task.between(boxes, groups)) == 179


def test_matrix(void):
    boxes, groups = void
    got = task.matrix(task.between(boxes, groups, 0.01), groups)
    assert got[("Heating", "Structure")] == 114
    assert got[("Structure", "Supply air")] == 22
    assert got[("Power", "Structure")] == 10
    assert got[("Heating", "Supply air")] == 12
    assert ("Structure", "Heating") not in got
    assert sum(got.values()) == 160


def test_matrix_of_plain_pairs():
    groups = {"a": "M", "b": "S", "c": "M", "d": "S"}
    assert task.matrix(
        [("a", "b"), ("b", "c"), ("c", "d")], groups
    ) == {("M", "S"): 3}
    assert task.matrix([], groups) == {}
