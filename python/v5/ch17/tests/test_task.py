"""Acceptance tests for the chapter 5.17 task: lacing for any
number of inputs, and pairing by key."""

import os
from importlib import import_module

import pytest

task = import_module(os.environ.get("TASK_MODULE", "task"))


def join(*parts):
    return "".join(str(p) for p in parts)


def test_shortest():
    assert task.lace("shortest", join, ["a", "b", "c"], [1, 2]) == [
        "a1",
        "b2",
    ]
    assert task.lace("shortest", join, ["a", "b"], [1, 2], ["x"]) == [
        "a1x"
    ]


def test_longest_repeats_the_last_item():
    assert task.lace("longest", join, ["a", "b", "c", "d"], [1, 2]) == [
        "a1",
        "b2",
        "c2",
        "d2",
    ]
    assert task.lace(
        "longest", join, ["a"], [1, 2], ["x", "y", "z"]
    ) == ["a1x", "a2y", "a2z"]


def test_an_empty_input():
    assert task.lace("shortest", join, ["a", "b"], []) == []
    assert task.lace("longest", join, ["a", "b"], []) == []


def test_a_single_value_is_a_list_of_one():
    assert task.lace("longest", join, ["a", "b", "c"], 7) == [
        "a7",
        "b7",
        "c7",
    ]
    assert task.lace("shortest", join, ["a", "b", "c"], 7) == ["a7"]
    assert task.lace("cross", join, "a", [1, 2]) == [["a1", "a2"]]


def test_the_shape_of_a_cross_product():
    got = task.lace("cross", join, ["a", "b", "c", "d"], [1, 2])
    assert len(got) == 4 and all(len(row) == 2 for row in got)


def test_the_order_of_a_cross_product():
    a, b = ["a", "b", "c"], [1, 2]
    got = task.lace("cross", join, a, b)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            assert got[i][j] == join(x, y)
    assert got[2] == ["c1", "c2"]


def test_a_cross_product_of_equal_lists():
    got = task.lace("cross", join, ["a", "b"], [1, 2])
    assert got == [["a1", "a2"], ["b1", "b2"]]


def test_a_cross_product_of_three_inputs():
    got = task.lace("cross", join, ["a", "b"], [1, 2, 3], ["x", "y"])
    assert len(got) == 2 and len(got[0]) == 3 and len(got[0][0]) == 2
    assert got[1][2] == ["b3x", "b3y"]
    assert task.flatten(got)[:3] == ["a1x", "a1y", "a2x"]


def test_a_cross_product_with_an_empty_input():
    assert task.lace("cross", join, ["a", "b"], []) == [[], []]
    assert task.lace("cross", join, [], ["a", "b"]) == []


def test_an_unknown_mode():
    with pytest.raises(ValueError):
        task.lace("auto", join, [1], [2])


def test_flatten():
    assert task.flatten([[1, [2, 3]], [], [[4]], 5]) == [1, 2, 3, 4, 5]
    assert task.flatten([]) == []


def test_pair_by_key():
    doors = [{"mark": "D-01"}, {"mark": "D-02"}, {"mark": "D-03"}]
    table = {"D-03": "Fire", "D-01": "Entrance", "D-99": "Privacy"}
    pairs, missing, unused = task.pair_by_key(
        doors, table, lambda d: d["mark"]
    )
    assert pairs == [(doors[0], "Entrance"), (doors[2], "Fire")]
    assert missing == [doors[1]] and unused == ["D-99"]
    assert task.pair_by_key([], table, len) == (
        [],
        [],
        ["D-01", "D-03", "D-99"],
    )
