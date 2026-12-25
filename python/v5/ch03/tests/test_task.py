"""Acceptance tests for the chapter 5.3 task: a class filter that
asks the schema."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

task = import_module(os.environ.get("TASK_MODULE", "task"))
S2 = ifcopenshell.schema_by_name("IFC2X3")
S4 = ifcopenshell.schema_by_name("IFC4")
S43 = ifcopenshell.schema_by_name("IFC4X3")


def test_a_leaf_is_only_itself():
    assert task.concrete(S4, "IfcBuildingStorey") == [
        "IfcBuildingStorey"
    ]


def test_walls_in_ifc4():
    assert task.concrete(S4, "IfcWall") == [
        "IfcWall",
        "IfcWallElementedCase",
        "IfcWallStandardCase",
    ]


def test_doors_are_not_door_types():
    assert task.concrete(S4, "IfcDoor") == [
        "IfcDoor",
        "IfcDoorStandardCase",
    ]


def test_walls_in_other_versions():
    assert task.concrete(S2, "IfcWall") == [
        "IfcWall",
        "IfcWallStandardCase",
    ]
    assert task.concrete(S43, "IfcWall") == [
        "IfcWall",
        "IfcWallStandardCase",
    ]


def test_abstract_entities_are_left_out():
    spatial = task.concrete(S4, "IfcSpatialStructureElement")
    assert spatial == [
        "IfcBuilding",
        "IfcBuildingStorey",
        "IfcSite",
        "IfcSpace",
    ]
    built = task.concrete(S4, "IfcBuildingElement")
    assert len(built) == 31 and "IfcBuildingElement" not in built
    assert "IfcCurtainWall" in built and "IfcWallStandardCase" in built


def test_any_case_and_sorted_without_repeats():
    assert task.concrete(S4, "IFCWALL") == task.concrete(S4, "IfcWall")
    rooted = task.concrete(S4, "IfcRoot")
    assert len(rooted) == 361
    assert rooted == sorted(set(rooted))


def test_unknown_names_are_refused():
    for bad in ("IfcWal", "IfcLabel", ""):
        with pytest.raises(ValueError):
            task.concrete(S4, bad)


def test_wall_and_curtain_wall_meet_above():
    assert (
        task.common_ancestor(S4, "IfcWall", "IfcCurtainWall")
        == "IfcBuildingElement"
    )
    assert (
        task.common_ancestor(S43, "IfcWall", "IfcCurtainWall")
        == "IfcBuiltElement"
    )


def test_an_entity_is_a_kind_of_itself():
    assert task.common_ancestor(S4, "IfcWall", "IfcWall") == "IfcWall"
    assert (
        task.common_ancestor(S4, "IfcWallStandardCase", "IfcWall")
        == "IfcWall"
    )
    assert (
        task.common_ancestor(S4, "IfcWall", "IfcWallStandardCase")
        == "IfcWall"
    )


def test_far_relatives_and_strangers():
    assert (
        task.common_ancestor(S4, "IfcDoor", "IfcDoorType")
        == "IfcObjectDefinition"
    )
    assert (
        task.common_ancestor(S4, "IfcWall", "IfcSpace") == "IfcProduct"
    )
    assert (
        task.common_ancestor(S4, "IfcWall", "IfcPropertySet")
        == "IfcRoot"
    )
    assert (
        task.common_ancestor(S4, "IfcWall", "IfcCartesianPoint") is None
    )


def test_portable_names():
    report = task.portable(
        ["IfcWall", "IfcDoorType", "IfcBuildingElement", "IfcBridge"],
        [S2, S4, S43],
    )
    assert report == {
        "everywhere": ["IfcWall"],
        "missing": {
            "IfcDoorType": ["IFC2X3"],
            "IfcBuildingElement": ["IFC4X3_ADD2"],
            "IfcBridge": ["IFC2X3", "IFC4"],
        },
    }


def test_portable_order_and_edges():
    report = task.portable(
        ["IfcSpace", "IfcNope", "IfcDoor"], [S4, S43]
    )
    assert report["everywhere"] == ["IfcSpace", "IfcDoor"]
    assert report["missing"] == {"IfcNope": ["IFC4", "IFC4X3_ADD2"]}
    assert task.portable([], [S4]) == {"everywhere": [], "missing": {}}
    assert task.portable(["IfcWall"], []) == {
        "everywhere": ["IfcWall"],
        "missing": {},
    }
