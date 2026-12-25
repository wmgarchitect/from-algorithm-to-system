"""Acceptance tests for the chapter 5.18 task: elements created
from a design and remembered by key."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from fake_revit import Doc, Param  # noqa: E402
from fins import fins  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
A, B = {"X": 1.0, "H": 3.0}, {"X": 2.0, "H": 3.0}


@pytest.fixture
def doc():
    return Doc()


def keyed(doc):
    """{key: element id} of the walls that carry a key."""
    return {
        w.param("GH Key").value: w.id
        for w in doc.collect("Walls")
        if w.param("GH Key") is not None
    }


def test_everything_is_new():
    assert task.reconcile({}, {"b": B, "a": A}) == (["a", "b"], [], [])


def test_nothing_to_do():
    assert task.reconcile({"a": A, "b": B}, {"a": dict(A), "b": B}) == (
        [],
        [],
        [],
    )


def test_a_changed_value_and_the_tolerance():
    moved = {"X": 1.5, "H": 3.0}
    near = {"X": 1.0 + 1e-9, "H": 3.0}
    assert task.reconcile({"a": A}, {"a": moved}) == ([], ["a"], [])
    assert task.reconcile({"a": A}, {"a": near}) == ([], [], [])
    assert task.reconcile({"a": A}, {"a": near}, tol=1e-12) == (
        [],
        ["a"],
        [],
    )


def test_create_update_and_delete_together():
    now = {"a": A, "b": B, "c": A}
    wanted = {"b": {"X": 9.0, "H": 3.0}, "c": A, "d": B}
    assert task.reconcile(now, wanted) == (["d"], ["b"], ["a"])


def test_the_first_run(doc):
    assert task.sync(doc, fins(8, 1200.0)) == {
        "created": 8,
        "updated": 0,
        "deleted": 0,
    }
    assert sorted(keyed(doc)) == [f"F-0{i}" for i in range(1, 9)]
    wall = doc.get(keyed(doc)["F-02"])
    assert wall.param("X").value == pytest.approx(2200 / 304.8)


def test_a_second_run_does_nothing(doc):
    task.sync(doc, fins(8, 1200.0))
    before = keyed(doc)
    assert task.sync(doc, fins(8, 1200.0)) == {
        "created": 0,
        "updated": 0,
        "deleted": 0,
    }
    assert keyed(doc) == before and len(doc.undo) == 1


def test_a_changed_spacing_updates_in_place(doc):
    task.sync(doc, fins(8, 1200.0))
    before = keyed(doc)
    assert task.sync(doc, fins(8, 1500.0)) == {
        "created": 0,
        "updated": 7,
        "deleted": 0,
    }
    assert keyed(doc) == before
    wall = doc.get(before["F-03"])
    assert wall.param("X").value == pytest.approx(4000 / 304.8)


def test_a_fin_removed_from_the_middle(doc):
    design = fins(6, 1500.0)
    task.sync(doc, design)
    before = keyed(doc)
    rest = [f for f in design if f["key"] != "F-03"]
    assert task.sync(doc, rest) == {
        "created": 0,
        "updated": 0,
        "deleted": 1,
    }
    after = keyed(doc)
    assert "F-03" not in after and doc.get(before["F-03"]) is None
    assert all(after[k] == before[k] for k in after)


def test_more_fins(doc):
    task.sync(doc, fins(4, 1500.0))
    before = keyed(doc)
    assert task.sync(doc, fins(6, 1500.0))["created"] == 2
    after = keyed(doc)
    assert (
        all(after[k] == before[k] for k in before) and len(after) == 6
    )


def test_walls_without_a_key_are_left_alone(doc):
    with doc.transaction("By hand"):
        mine = doc.create(
            "Walls", "Partition", X=3.0, Depth=1.0, Height=9.0
        )
    task.sync(doc, fins(3, 1200.0))
    task.sync(doc, [])
    assert [w.id for w in doc.collect("Walls")] == [mine]
    assert doc.get(mine).param("X").value == 3.0


def test_only_what_differs_is_written(doc):
    task.sync(doc, fins(2, 1200.0))
    wall = doc.get(keyed(doc)["F-01"])
    wall.params["Height"] = Param(
        "Double", 3000 / 304.8, read_only=True
    )
    taller = fins(2, 1500.0)
    assert task.sync(doc, taller)["updated"] == 1
    assert doc.get(keyed(doc)["F-02"]).param("X").value == (
        pytest.approx(2500 / 304.8)
    )


def test_one_transaction_for_each_run_that_changes(doc):
    task.sync(doc, fins(4, 1200.0))
    task.sync(doc, fins(4, 1200.0))
    task.sync(doc, fins(5, 1300.0), title="More fins")
    assert doc.undo == ["Fins", "More fins"]
    assert task.sync(doc, []) == {
        "created": 0,
        "updated": 0,
        "deleted": 5,
    }
