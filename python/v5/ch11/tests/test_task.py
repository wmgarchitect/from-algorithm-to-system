"""Acceptance tests for the chapter 5.11 task: two rules with four
outcomes, a summary and a status."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell.util.unit
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_full  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def clinic():
    return clinic_full.build()


@pytest.fixture
def fresh():
    return clinic_full.build()


def by_door(results):
    return {name: outcome for _, name, outcome, _ in results}


def fire_type(model):
    return next(
        t for t in model.by_type("IfcDoorType") if t.Name == "Fire 1000"
    )


def set_prop(model, holder, name, value):
    """Change (value given) or delete (None) a property of a type."""
    pset = holder.HasPropertySets[0]
    if value is None:
        pset.HasProperties = [
            p for p in pset.HasProperties if p.Name != name
        ]
        return
    for p in pset.HasProperties:
        if p.Name == name:
            p.NominalValue = model.create_entity(*value)


def test_stair_doors_of_the_clinic(clinic):
    got = by_door(task.stair_doors(clinic))
    assert got["D-06"] == "fail" and got["D-08"] == "pass"
    assert list(got.values()).count("n/a") == 12 and len(got) == 14


def test_results_have_four_fields_and_a_note_on_failure(clinic):
    results = task.stair_doors(clinic)
    assert all(len(r) == 4 and r[0] == "S1" for r in results)
    assert all(r[3] for r in results if r[2] == "fail")


def test_a_rating_that_is_not_stated(fresh):
    set_prop(fresh, fire_type(fresh), "FireRating", None)
    got = by_door(task.stair_doors(fresh))
    assert got["D-06"] == "unknown" and got["D-08"] == "unknown"


def test_a_rating_without_a_number(fresh):
    set_prop(
        fresh, fire_type(fresh), "FireRating", ("IfcLabel", "fire")
    )
    got = by_door(task.stair_doors(fresh))
    assert got["D-08"] == "unknown"


def test_self_closing_that_is_not_stated(fresh):
    set_prop(fresh, fire_type(fresh), "SelfClosing", None)
    got = by_door(task.stair_doors(fresh))
    assert got["D-08"] == "unknown" and got["D-06"] == "fail"


def test_a_rating_that_is_too_low(fresh):
    set_prop(
        fresh, fire_type(fresh), "FireRating", ("IfcLabel", "EI 15")
    )
    assert by_door(task.stair_doors(fresh))["D-08"] == "fail"
    assert by_door(task.stair_doors(fresh, least=15))["D-08"] == "pass"


def test_exit_widths_of_the_clinic(clinic):
    got = by_door(task.exit_widths(clinic))
    assert got["D-01"] == "pass" and got["D-14"] == "pass"
    assert list(got.values()).count("n/a") == 12


def test_an_exit_that_is_too_narrow(clinic):
    got = by_door(task.exit_widths(clinic, least=1.75))
    assert got["D-01"] == "fail" and got["D-14"] == "fail"
    assert (
        by_door(task.exit_widths(clinic, least=1.7))["D-01"] == "pass"
    )


def test_an_exit_without_a_width(fresh):
    door = next(d for d in fresh.by_type("IfcDoor") if d.Name == "D-14")
    door.OverallWidth = None
    got = by_door(task.exit_widths(fresh))
    assert got["D-14"] == "unknown" and got["D-01"] == "pass"


def test_a_model_in_millimetres(clinic):
    mm = ifcopenshell.util.unit.convert_file_length_units(
        clinic, "MILLIMETERS"
    )
    assert by_door(task.exit_widths(mm)) == by_door(
        task.exit_widths(clinic)
    )
    assert by_door(task.exit_widths(mm, least=1.75))["D-01"] == "fail"


def test_summary(clinic):
    results = task.stair_doors(clinic) + task.exit_widths(clinic)
    assert task.summary(results) == {
        "S1": {"pass": 1, "fail": 1, "n/a": 12, "unknown": 0},
        "S2": {"pass": 2, "fail": 0, "n/a": 12, "unknown": 0},
    }


def test_status():
    assert task.status(
        [("S1", "a", "pass", ""), ("S1", "b", "n/a", "")]
    ) == ("pass")
    assert task.status(
        [("S1", "a", "pass", ""), ("S1", "b", "unknown", "x")]
    ) == ("undetermined")
    assert (
        task.status(
            [("S1", "a", "unknown", "x"), ("S1", "b", "fail", "y")]
        )
        == "fail"
    )
    assert task.status([]) == "pass"
