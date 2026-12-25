"""Acceptance tests for the chapter 5.15 task: parameters and SI
values from a Revit-shaped document."""

import copy
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from fake_revit import FOOT, INVALID, Param, clinic_doc  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture
def doc():
    return clinic_doc()


def door(doc, mark):
    return next(
        d for d in doc.collect("Doors") if d.param("Mark").value == mark
    )


def room(doc, name):
    return next(r for r in doc.collect("Rooms") if r.name == name)


def test_an_instance_parameter(doc):
    assert task.lookup(doc, door(doc, "D-06"), "Mark") == (
        "D-06",
        "instance",
    )
    assert task.lookup(doc, door(doc, "D-08"), "Self Closing") == (
        1,
        "instance",
    )


def test_a_type_parameter(doc):
    assert task.lookup(doc, door(doc, "D-06"), "Fire Rating") == (
        "EI 30",
        "type",
    )
    value, where = task.lookup(doc, door(doc, "D-01"), "Width")
    assert where == "type" and value == pytest.approx(1.8 / FOOT)


def test_a_parameter_without_a_value(doc):
    assert task.lookup(doc, door(doc, "D-02"), "Fire Rating") == (
        None,
        "type",
    )
    assert task.lookup(doc, door(doc, "D-02"), "Comments") == (
        None,
        "instance",
    )


def test_a_parameter_that_does_not_exist(doc):
    with pytest.raises(KeyError):
        task.lookup(doc, door(doc, "D-02"), "Acoustic Rating")
    with pytest.raises(KeyError):
        task.lookup(doc, room(doc, "Lobby"), "Width")


def test_an_invalid_element_id(doc):
    lobby = room(doc, "Lobby")
    lobby.params["Level"] = Param("ElementId", INVALID)
    assert task.lookup(doc, lobby, "Level") == (None, "instance")


def test_zero_is_a_value(doc):
    assert task.lookup(doc, door(doc, "D-06"), "Self Closing") == (
        0,
        "instance",
    )
    ground = next(
        v for v in doc.collect("Levels") if v.name == "Ground"
    )
    assert task.lookup(doc, ground, "Elevation") == (0.0, "instance")


def test_metres(doc):
    assert task.metres(doc, door(doc, "D-02"), "Width") == (
        pytest.approx(0.9)
    )
    assert task.metres(doc, door(doc, "D-14"), "Height") == (
        pytest.approx(2.1)
    )
    lobby = room(doc, "Lobby")
    lobby.params["Perimeter"] = Param("Double", None, True)
    assert task.metres(doc, lobby, "Perimeter") is None


def test_storeys(doc):
    assert task.storeys(doc) == {"Ground": 0.0, "First": 3.2}


def test_storeys_with_a_new_level(doc):
    doc.add("Levels", "Roof", Elevation=Param("Double", 21.0, True))
    assert task.storeys(doc)["Roof"] == 6.401
    assert len(task.storeys(doc)) == 3


def test_area_by_storey(doc):
    assert task.area_by_storey(doc) == {"Ground": 82.0, "First": 65.0}


def test_rooms_without_a_level_or_an_area(doc):
    room(doc, "Store").params["Level"] = Param("ElementId", INVALID)
    room(doc, "WC").params["Area"] = Param("Double", None, True)
    assert task.area_by_storey(doc) == {
        "Ground": 77.5,
        "First": 59.0,
        None: 6.0,
    }


def test_nothing_is_changed_and_an_empty_document(doc):
    before = copy.deepcopy(doc)
    task.storeys(doc)
    task.area_by_storey(doc)
    assert vars(doc) == vars(before)
    empty = type(doc)()
    assert (
        task.storeys(empty) == {} and task.area_by_storey(empty) == {}
    )
