"""Acceptance tests for the chapter 5.14 task: fingerprints with no
instance numbers in them, and a diff by GlobalId."""

import json
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import versions  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def first():
    return versions.week1()


@pytest.fixture(scope="module")
def again(first):
    return versions.reexport(first)


@pytest.fixture(scope="module")
def second(first):
    return versions.reexport(versions.week2(first), shift=5000)


@pytest.fixture
def fresh():
    return versions.week1()


def named(model, name, kind="IfcProduct"):
    return next(e for e in model.by_type(kind) if e.Name == name)


def own_pset(door):
    return door.IsDefinedBy[0].RelatingPropertyDefinition


def test_plain_values():
    assert task.plain(2.1) == 2.1 and task.plain(None) is None
    assert task.plain("D-06") == "D-06" and task.plain(True) is True
    assert task.plain((1.0, 2.0, (3, 4))) == [1.0, 2.0, [3, 4]]


def test_a_reference_to_an_instance_with_a_globalid(first):
    door = named(first, "D-06")
    rel = door.IsTypedBy[0]
    assert task.plain(rel.RelatingType) == {
        "ref": rel.RelatingType.GlobalId
    }
    assert task.plain(door) == {"ref": door.GlobalId}


def test_an_instance_without_a_globalid_has_no_numbers(first, again):
    one = task.plain(named(first, "D-06").ObjectPlacement)
    two = task.plain(named(again, "D-06").ObjectPlacement)
    assert one == two and one["is"] == "IfcLocalPlacement"
    assert "#" not in json.dumps(one)


def test_a_typed_value(first):
    value = own_pset(named(first, "D-06")).HasProperties[0].NominalValue
    assert task.plain(value) == {"is": "IfcBoolean", "has": [False]}


def test_an_element_and_its_twin(first, again):
    for name in ("D-06", "Lobby", "EW-G1", "ST-1"):
        a, b = named(first, name), named(again, name)
        assert a.id() != b.id()
        assert task.fingerprint(a) == task.fingerprint(b), name
    assert len(task.fingerprint(named(first, "D-06"))) == 40


def test_a_property_set_and_a_changed_value(first, again, second):
    a = own_pset(named(first, "D-06"))
    assert task.fingerprint(a) == task.fingerprint(
        again.by_guid(a.GlobalId)
    )
    assert task.fingerprint(a) != task.fingerprint(
        second.by_guid(a.GlobalId)
    )


def test_a_set_of_references_in_another_order(fresh, first):
    rel = named(fresh, "Ground").ContainsElements[0]
    before = task.fingerprint(rel)
    rel.RelatedElements = list(reversed(rel.RelatedElements))
    assert task.fingerprint(rel) == before
    assert task.plain((1, 2)) == [1, 2] and task.plain((2, 1)) == [2, 1]


def test_a_changed_name_and_the_owner_history(fresh, first):
    wall = named(fresh, "PW-G1")
    same = task.fingerprint(named(first, "PW-G1"))
    assert task.fingerprint(wall) == same
    wall.OwnerHistory = None
    assert task.fingerprint(wall) == same
    wall.Name = "PW-G1a"
    assert task.fingerprint(wall) != same


def test_a_model_and_its_own_reexport(first, again):
    assert task.diff(first, again) == {
        "added": [],
        "removed": [],
        "changed": [],
    }


def test_added_and_removed(first, second):
    got = task.diff(first, second)
    old_window = named(first, "W-12").GlobalId
    new_window = named(second, "W-12").GlobalId
    assert named(first, "D-12").GlobalId in got["removed"]
    assert old_window in got["removed"] and new_window in got["added"]
    assert named(second, "D-15").GlobalId in got["added"]
    assert got["added"] == sorted(got["added"])


def test_changed(first, second):
    changed = task.diff(first, second)["changed"]
    for name in ("D-02", "D-07", "PW-G1"):
        assert named(first, name).GlobalId in changed, name
    door = named(first, "D-06")
    assert own_pset(door).GlobalId in changed
    assert door.GlobalId not in changed
    for name in ("D-01", "Lobby", "EW-G1", "W-G1"):
        assert named(first, name).GlobalId not in changed, name
    assert len(changed) < 15


def test_the_other_way_round(first, second):
    there, back = task.diff(first, second), task.diff(second, first)
    assert there["added"] == back["removed"]
    assert there["removed"] == back["added"]
    assert there["changed"] == back["changed"]
