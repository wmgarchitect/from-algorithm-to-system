"""Acceptance tests for the chapter 4.19 task: component calls."""

import copy
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def test_item_access_calls_once_per_item():
    out, calls = task.run(
        lambda x: x * 2, [{(0,): [1, 2, 3]}], ["item"]
    )
    assert out == {(0,): [2, 4, 6]} and calls == 3


def test_longest_list_between_item_inputs():
    pts, radii = {(0,): ["a", "b", "c"]}, {(0,): [1, 2]}
    out, calls = task.run(
        lambda p, r: f"{p}{r}", [pts, radii], ["item", "item"]
    )
    assert out == {(0,): ["a1", "b2", "c2"]} and calls == 3


def test_list_access_gets_the_whole_branch():
    t = {(0,): [1.0, 2.0, 3.0], (1,): [10.0]}
    out, calls = task.run(lambda xs: sum(xs) / len(xs), [t], ["list"])
    assert out == {(0,): [2.0], (1,): [10.0]} and calls == 2


def test_item_and_list_inputs_together():
    items = {(0,): [0, 1, 2]}
    sizes = {(0,): [5, 6, 7, 8]}
    out, calls = task.run(
        lambda i, xs: xs[i] + len(xs), [items, sizes], ["item", "list"]
    )
    assert out == {(0,): [9, 10, 11]} and calls == 3


def test_tree_access():
    t = {(0,): [1, 2], (1,): [3]}

    def count(tr):
        return sum(len(b) for b in tr.values())

    assert task.run(count, [t], ["tree"]) == ({(0,): [3]}, 1)
    out, calls = task.run(
        lambda x, tr: x * count(tr),
        [{(0,): [1, 2]}, t],
        ["item", "tree"],
    )
    assert out == {(0,): [3, 6]} and calls == 2


def test_fewer_branches_repeat_the_last():
    pts = {(0,): [1], (1,): [2], (2,): [3]}
    scale = {(0,): [10]}
    out, calls = task.run(
        lambda p, s: p * s, [pts, scale], ["item", "item"]
    )
    assert out == {(0,): [10], (1,): [20], (2,): [30]} and calls == 3


def test_output_paths_from_the_input_with_most_branches():
    a = {(0, 0): [1]}
    b = {(0, 5): [1], (0, 2): [2]}
    c = {(3, 1): [1], (3, 0): [2]}
    out, _ = task.run(
        lambda x, y, z: x + y + z, [a, b, c], ["item", "item", "item"]
    )
    assert sorted(out) == [(0, 2), (0, 5)]
    assert out == {(0, 2): [5], (0, 5): [3]}


def test_empty_branch_gives_no_calls_but_keeps_the_branch():
    t = {(0,): [1, 2], (1,): [], (2,): [3]}
    out, calls = task.run(lambda x: x, [t], ["item"])
    assert out == {(0,): [1, 2], (1,): [], (2,): [3]} and calls == 3
    lists = {(0,): [1, 2], (1,): []}
    out, calls = task.run(len, [lists], ["list"])
    assert out == {(0,): [2], (1,): []} and calls == 1


def test_list_inputs_only_with_branches():
    a = {(0,): [1, 2], (1,): [3, 4, 5]}
    b = {(0,): ["x"]}
    out, calls = task.run(
        lambda xs, ys: len(xs) * len(ys), [a, b], ["list", "list"]
    )
    assert out == {(0,): [2], (1,): [3]} and calls == 2


def test_no_branches_no_calls():
    assert task.run(lambda x: x, [{}], ["item"]) == ({}, 0)


def test_bad_arguments():
    for inputs, access in (
        ([], []),
        ([{(0,): [1]}], []),
        ([{(0,): [1]}], ["items"]),
    ):
        with pytest.raises(ValueError):
            task.run(lambda *a: a, inputs, access)


def test_inputs_not_changed():
    a = {(1,): [3, 1, 2], (0,): [5]}
    b = {(0,): [[1, 2], [3]]}
    before = copy.deepcopy((a, b))
    task.run(lambda x, y: x, [a, b], ["item", "list"])
    assert (a, b) == before
