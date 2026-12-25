"""Acceptance tests for the chapter 5.16 task: planned changes,
one transaction, all or nothing."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from fake_revit import (  # noqa: E402
    ModificationOutsideTransaction,
    Param,
    ReadOnlyParameter,
    clinic_doc,
)

task = import_module(os.environ.get("TASK_MODULE", "task"))
PUBLIC = {"Lobby": "Public", "Reception": "Public", "WC": "Public"}


@pytest.fixture
def doc():
    return clinic_doc()


def departments(doc):
    return {
        r.name: r.param("Department").value
        for r in doc.collect("Rooms")
        if r.param("Department").value is not None
    }


def test_changes_for_three_rooms(doc):
    found = task.changes(doc, PUBLIC)
    assert len(found) == 3 and found == sorted(found)
    assert {value for _, _, value in found} == {"Public"}
    assert {name for _, name, _ in found} == {"Department"}


def test_changes_do_not_touch_the_document(doc):
    task.changes(doc, PUBLIC)
    assert departments(doc) == {} and doc.undo == []


def test_apply_in_one_transaction(doc):
    assert (
        task.apply(doc, task.changes(doc, PUBLIC), "Departments") == 3
    )
    assert departments(doc) == PUBLIC
    assert doc.undo == ["Departments"]


def test_no_changes_no_transaction(doc):
    assert task.apply(doc, [], "Nothing") == 0
    assert doc.undo == []


def test_a_second_run_changes_nothing(doc):
    task.run(doc, PUBLIC)
    assert task.changes(doc, PUBLIC) == []
    assert task.run(doc, PUBLIC)["changed"] == 0
    assert len(doc.undo) == 1


def test_a_room_no_longer_wanted_is_cleared(doc):
    task.run(doc, PUBLIC)
    less = {"Lobby": "Public", "Reception": "Public"}
    found = task.changes(doc, less)
    assert len(found) == 1 and found[0][2] is None
    assert task.run(doc, less)["changed"] == 1
    assert departments(doc) == less
    assert len(doc.undo) == 2


def test_a_changed_department(doc):
    task.run(doc, PUBLIC)
    task.run(doc, dict(PUBLIC, WC="Staff"))
    assert departments(doc)["WC"] == "Staff"
    assert len(doc.undo) == 2


def test_set_and_clear_in_the_same_run(doc):
    task.run(doc, {"Lobby": "Public", "Store": "Staff"})
    report = task.run(doc, {"Lobby": "Public", "Staff": "Staff"})
    assert report["changed"] == 2
    assert departments(doc) == {"Lobby": "Public", "Staff": "Staff"}
    assert len(doc.undo) == 2


def test_a_failure_leaves_nothing_behind(doc):
    room = next(r for r in doc.collect("Rooms") if r.name == "WC")
    room.params["Department"] = Param("String", None, read_only=True)
    with pytest.raises(ReadOnlyParameter):
        task.run(doc, PUBLIC)
    assert departments(doc) == {} and doc.undo == []


def test_names_that_are_not_rooms(doc):
    report = task.run(doc, dict(PUBLIC, Garage="Staff", Attic="Staff"))
    assert report == {"changed": 3, "unknown": ["Attic", "Garage"]}


def test_nothing_is_written_outside_a_transaction(doc):
    task.run(doc, PUBLIC)
    try:
        task.run(doc, {})
    except ModificationOutsideTransaction:
        pytest.fail("a parameter was set outside the transaction")
    assert departments(doc) == {}


def test_an_empty_request_on_a_clean_document(doc):
    assert task.run(doc, {}) == {"changed": 0, "unknown": []}
    assert doc.undo == []
