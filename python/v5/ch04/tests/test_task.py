"""Acceptance tests for the chapter 5.4 task: select, by_storey and
typeless on the clinic model."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell.guid
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from clinic import build  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture
def model():
    return build()


def names(instances):
    return [i.Name for i in instances]


def test_all_doors_sorted_by_name(model):
    doors = task.select(model, "IfcDoor")
    assert names(doors) == [f"D-{n:02}" for n in range(1, 15)]
    assert all(d.is_a("IfcDoor") for d in doors)


def test_walls_of_every_kind(model):
    walls = task.select(model, "IfcWall")
    assert len(walls) == 18
    assert {w.is_a() for w in walls} == {
        "IfcWall",
        "IfcWallStandardCase",
    }


def test_one_attribute(model):
    assert names(task.select(model, "IfcDoor", Name="D-06")) == ["D-06"]
    assert names(task.select(model, "IfcDoor", OverallWidth=1.0)) == [
        "D-03",
        "D-04",
        "D-05",
        "D-06",
        "D-08",
        "D-09",
        "D-11",
    ]


def test_several_attributes_and_no_match(model):
    assert names(
        task.select(
            model, "IfcDoor", OverallWidth=1.8, OverallHeight=2.1
        )
    ) == ["D-01", "D-14"]
    assert task.select(model, "IfcDoor", Name="D-99") == []
    assert names(
        task.select(model, "IfcSlab", PredefinedType="ROOF")
    ) == ["S-R"]


def test_none_matches_an_unset_attribute(model):
    assert len(task.select(model, "IfcWall", Description=None)) == 18
    assert task.select(model, "IfcDoor", Name=None) == []
    model.by_type("IfcStair")[0].Name = None
    assert len(task.select(model, "IfcStair", Name=None)) == 1


def test_unknown_class_and_attribute(model):
    for cls, where in (
        ("IfcDoors", {}),
        ("IfcDoor", {"FireRating": "EI 30"}),
        ("IfcElement", {"OverallWidth": 1.0}),
    ):
        with pytest.raises(ValueError):
            task.select(model, cls, **where)


def test_an_abstract_class_selects_its_kinds(model):
    assert len(task.select(model, "IfcElement")) == 50
    assert len(task.select(model, "IfcBuildingElement", Tag=None)) == 50


def test_same_names_are_ordered_by_id(model):
    twins = [
        model.create_entity(
            "IfcDoor", GlobalId=ifcopenshell.guid.new(), Name="D-02"
        )
        for _ in range(2)
    ]
    found = task.select(model, "IfcDoor", Name="D-02")
    assert len(found) == 3
    assert [d.id() for d in found] == sorted(d.id() for d in found)
    assert twins[0] in found


def test_everything_by_storey(model):
    storeys = task.by_storey(model)
    assert {k: len(v) for k, v in storeys.items()} == {
        "Ground": 26,
        "First": 24,
    }
    assert storeys["Ground"] == sorted(storeys["Ground"])
    assert "ST-1" in storeys["Ground"] and "S-R" in storeys["First"]


def test_one_class_by_storey(model):
    assert task.by_storey(model, "IfcDoor") == {
        "Ground": [f"D-{n:02}" for n in range(1, 8)],
        "First": [f"D-{n:02}" for n in range(8, 15)],
    }
    assert task.by_storey(model, "IfcStair") == {"Ground": ["ST-1"]}
    assert task.by_storey(model, "IfcRoof") == {}
    assert len(task.by_storey(model, "IfcWall")["First"]) == 9


def test_an_element_in_no_storey(model):
    model.create_entity(
        "IfcDoor", GlobalId=ifcopenshell.guid.new(), Name="D-15"
    )
    doors = task.by_storey(model, "IfcDoor")
    assert doors["(none)"] == ["D-15"] and len(doors["Ground"]) == 7


def test_typeless(model):
    assert task.typeless(model, "IfcDoor") == []
    assert task.typeless(model, "IfcSlab") == ["S-1", "S-G", "S-R"]
    assert len(task.typeless(model, "IfcWall")) == 18
    model.create_entity(
        "IfcDoor", GlobalId=ifcopenshell.guid.new(), Name="D-15"
    )
    assert task.typeless(model, "IfcDoor") == ["D-15"]
