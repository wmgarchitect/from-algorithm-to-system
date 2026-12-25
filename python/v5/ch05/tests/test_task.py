"""Acceptance tests for the chapter 5.5 task: contents, hosted,
unplaced and mismatched on the clinic with its relationships."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell.api
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from clinic import _new  # noqa: E402
from clinic_links import build  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
PARTS = ["CW-1/M1", "CW-1/M2", "CW-1/P1", "CW-1/P2", "CW-1/P3"]


@pytest.fixture
def model():
    return build()


def named(model, name):
    return next(
        e for e in model.by_type("IfcProduct") if e.Name == name
    )


def run(model, usecase, **settings):
    return ifcopenshell.api.run(usecase, model, **settings)


def test_a_storey_without_assemblies(model):
    first = task.contents(model, "First")
    assert len(first) == 24 and first == sorted(first)
    assert "D-08" in first and "S-R" in first and "ST-1" not in first


def test_parts_of_an_assembly_are_in_the_storey(model):
    ground = task.contents(model, "Ground")
    assert len(ground) == 30
    assert all(p in ground for p in PARTS + ["CW-1"])
    assert "Object 13" not in ground and "Object 12" in ground


def test_openings_are_left_out(model):
    for name in ("Ground", "First", "Clinic"):
        assert not any(
            n.startswith("O-") for n in task.contents(model, name)
        )


def test_a_building_has_its_storeys_contents(model):
    building = task.contents(model, "Clinic")
    assert len(building) == 55 and "ST-1" in building
    assert set(task.contents(model, "Ground")) < set(building)
    assert task.contents(model, "Site") == building


def test_a_space_contains_nothing_here(model):
    assert task.contents(model, "Lobby") == []


def test_unknown_spatial_names(model):
    for bad in ("Basement", "D-01", ""):
        with pytest.raises(ValueError):
            task.contents(model, bad)


def test_a_part_of_a_part(model):
    gasket = _new(model, "IfcMember", "CW-1/P1/G")
    run(
        model,
        "aggregate.assign_object",
        products=[gasket],
        relating_object=named(model, "CW-1/P1"),
    )
    assert "CW-1/P1/G" in task.contents(model, "Ground")
    assert len(task.contents(model, "Clinic")) == 56


def test_hosted(model):
    assert task.hosted(model, "PW-G1") == ["D-02", "D-07"]
    assert task.hosted(model, "PW-G3") == ["D-05", "D-12"]
    assert task.hosted(model, "PW-G5") == []
    assert task.hosted(model, "EW-G2") == []


def test_hosted_edges(model):
    assert task.hosted(model, "D-01") == []
    with pytest.raises(ValueError):
        task.hosted(model, "PW-99")


def test_unplaced(model):
    assert task.unplaced(model) == ["Object 13"]
    run(
        model,
        "spatial.unassign_container",
        products=[named(model, "CW-1")],
    )
    assert task.unplaced(model) == ["CW-1"] + PARTS + ["Object 13"]


def test_mismatched(model):
    assert task.mismatched(model) == [
        ("D-12", "First", "PW-G3", "Ground")
    ]


def test_mismatched_after_changes(model):
    run(
        model,
        "spatial.assign_container",
        products=[named(model, "D-12")],
        relating_structure=named(model, "Ground"),
    )
    assert task.mismatched(model) == []
    run(
        model,
        "spatial.unassign_container",
        products=[named(model, "D-01")],
    )
    assert task.mismatched(model) == []
    run(
        model,
        "spatial.assign_container",
        products=[named(model, "D-01")],
        relating_structure=named(model, "Clinic"),
    )
    assert task.mismatched(model) == [("D-01", None, "EW-G1", "Ground")]
