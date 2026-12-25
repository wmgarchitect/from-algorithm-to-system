"""Acceptance tests for the chapter 5.8 task: neighbours, doors to
an exit, areas by zone and travel distance."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_spaces  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def clinic():
    return clinic_spaces.build()


@pytest.fixture
def fresh():
    return clinic_spaces.build()


def shut(model, mark):
    """The door is no longer a fire exit."""
    door = next(d for d in model.by_type("IfcDoor") if d.Name == mark)
    for rel in door.IsDefinedBy:
        for p in rel.RelatingPropertyDefinition.HasProperties:
            if p.Name == "FireExit":
                p.NominalValue = model.create_entity(
                    "IfcBoolean", False
                )


def test_neighbours_of_the_lobby(clinic):
    assert task.neighbours(clinic, "Lobby") == [
        ("D-01", None),
        ("D-02", "WC"),
        ("D-03", "Consult 1"),
        ("D-04", "Consult 2"),
        ("D-05", "Reception"),
    ]


def test_a_stair_is_a_connector(clinic):
    assert task.neighbours(clinic, "Stair G") == [
        ("D-06", "Reception"),
        ("ST-1", "Stair 1"),
    ]
    assert task.neighbours(clinic, "Store") == [
        ("D-11", "Treatment"),
        ("D-13", "Staff"),
    ]


def test_not_a_space(clinic):
    for name in ("Garage", "D-01", "Ground"):
        with pytest.raises(ValueError):
            task.neighbours(clinic, name)


def test_doors_to_exit(clinic):
    steps = task.doors_to_exit(clinic)
    assert steps["Lobby"] == 1 and steps["Landing"] == 1
    assert steps["Reception"] == 2 and steps["Stair 1"] == 2
    assert steps["Stair G"] == 3 and steps["Store"] == 3
    assert len(steps) == 11


def test_doors_to_exit_with_one_exit_gone(fresh):
    shut(fresh, "D-14")
    steps = task.doors_to_exit(fresh)
    assert steps["Lobby"] == 1 and steps["Stair G"] == 3
    assert steps["Stair 1"] == 4 and steps["Landing"] == 5
    assert steps["Treatment"] == 6 and steps["Store"] == 7


def test_a_room_with_no_way_out(fresh):
    for rel in fresh.by_type("IfcRelSpaceBoundary"):
        if rel.RelatingSpace.Name == "WC":
            fresh.remove(rel)
    assert task.doors_to_exit(fresh)["WC"] is None
    assert task.neighbours(fresh, "WC") == []
    assert task.travel(fresh, "WC") is None
    assert task.neighbours(fresh, "Lobby")[1] == ("D-02", None)


def test_zone_areas(clinic):
    areas = task.zone_areas(clinic)
    assert areas == pytest.approx(
        {
            "Public": 45.0,
            "Clinical": 50.0,
            "Staff": 18.0,
            "Escape": 18.0,
            None: 16.0,
        }
    )


def test_travel_from_a_room_with_an_exit(clinic):
    assert task.travel(clinic, "Lobby") == 2.0
    assert task.travel(clinic, "Landing") == 2.0


def test_travel_on_the_ground_storey(clinic):
    assert task.travel(clinic, "Consult 1") == 6.02
    assert task.travel(clinic, "Reception") == 6.22
    assert task.travel(clinic, "Stair G") == 10.24


def test_travel_on_the_first_storey(clinic):
    assert task.travel(clinic, "Store") == 6.33
    assert task.travel(clinic, "Staff") == 5.5
    assert task.travel(clinic, "Treatment") == 5.58


def test_travel_down_the_stair(clinic):
    assert task.travel(clinic, "Landing", closed=("D-14",)) == 20.25
    assert task.travel(clinic, "Store", closed=("D-14",)) == 25.12
    assert task.travel(clinic, "Store", closed=("D-14", "D-13")) == (
        25.72
    )


def test_travel_does_not_depend_on_how_the_building_is_turned():
    square = clinic_spaces.build(rotated=False)
    assert task.travel(square, "Store") == 6.33
    assert task.travel(square, "Stair G") == 10.24
    assert task.travel(square, "Landing", closed=("D-14", "D-08")) is (
        None
    )
