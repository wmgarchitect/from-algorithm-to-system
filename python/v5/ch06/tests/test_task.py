"""Acceptance tests for the chapter 5.6 task: property values with
their source, and lengths and areas in SI units."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import annex  # noqa: E402
import clinic_data  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def clinic():
    return clinic_data.build()


@pytest.fixture(scope="module")
def mm():
    return annex.build()


@pytest.fixture
def feet():
    return annex.build("FEET", metric=False)


def named(model, name):
    return next(
        e for e in model.by_type("IfcProduct") if e.Name == name
    )


def test_a_value_from_the_type(clinic):
    door = named(clinic, "D-08")
    assert task.prop(door, "Pset_DoorCommon", "FireRating") == (
        "EI 30",
        "type",
    )
    assert task.prop(door, "Pset_DoorCommon", "SelfClosing") == (
        True,
        "type",
    )


def test_the_elements_own_value_wins(clinic):
    door = named(clinic, "D-11")
    assert task.prop(door, "Pset_DoorCommon", "FireRating") == (
        "EI 60",
        "own",
    )
    assert task.prop(door, "Pset_DoorCommon", "SelfClosing") == (
        True,
        "type",
    )


def test_false_is_a_value(clinic):
    door = named(clinic, "D-06")
    assert task.prop(door, "Pset_DoorCommon", "SelfClosing") == (
        False,
        "own",
    )


def test_an_element_without_a_type(clinic):
    assert task.prop(
        named(clinic, "EW-G1"), "Pset_WallCommon", "IsExternal"
    ) == (True, "own")
    assert task.prop(
        named(clinic, "PW-G1"), "Pset_WallCommon", "IsExternal"
    ) == (False, "own")
    value, source = task.prop(
        named(clinic, "EW-11"),
        "Pset_WallCommon",
        "ThermalTransmittance",
    )
    assert value == pytest.approx(0.25) and source == "own"


def test_a_property_set_of_the_offices_own(clinic):
    assert task.prop(
        named(clinic, "D-01"), "Clinic_Door", "Ironmongery"
    ) == ("Set B", "own")


def test_missing_values_raise(clinic):
    cases = [
        ("D-02", "Pset_DoorCommon", "FireRating"),
        ("D-02", "Pset_Missing", "FireRating"),
        ("D-02", "Clinic_Door", "Ironmongery"),
        ("W-G1", "Pset_WindowCommon", "IsExternal"),
        ("Lobby", "Qto_SpaceBaseQuantities", "NetFloorArea"),
    ]
    for name, pset, prop in cases:
        with pytest.raises(KeyError):
            task.prop(named(clinic, name), pset, prop)


def test_to_metres(clinic, mm, feet):
    assert task.to_metres(clinic, 2.1) == pytest.approx(2.1)
    assert task.to_metres(mm, 900.0) == pytest.approx(0.9)
    assert task.to_metres(feet, 10.0) == pytest.approx(3.048)


def test_door_area_in_metres(clinic):
    assert task.door_area(clinic, named(clinic, "D-01")) == (
        pytest.approx(3.78)
    )
    assert task.door_area(clinic, named(clinic, "D-02")) == (
        pytest.approx(1.89)
    )


def test_door_area_in_millimetres(mm):
    assert task.door_area(mm, named(mm, "A-01")) == pytest.approx(1.89)
    assert task.door_area(mm, named(mm, "A-04")) == pytest.approx(3.78)


def test_door_area_in_feet_and_missing_sizes(feet):
    door = named(feet, "A-01")
    door.OverallWidth, door.OverallHeight = 3.0, 7.0
    assert task.door_area(feet, door) == pytest.approx(
        1.95096, abs=1e-5
    )
    door.OverallHeight = None
    assert task.door_area(feet, door) is None


def test_net_floor_area_of_each_model(clinic, mm):
    assert task.net_floor_area([clinic]) == pytest.approx(147.0)
    assert task.net_floor_area([mm]) == pytest.approx(29.5)


def test_net_floor_area_together_and_empty(clinic, mm, feet):
    assert task.net_floor_area([clinic, mm]) == pytest.approx(176.5)
    assert task.net_floor_area([feet]) == pytest.approx(29.5)
    assert task.net_floor_area([]) == 0.0
