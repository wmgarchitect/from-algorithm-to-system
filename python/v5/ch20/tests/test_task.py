"""Acceptance tests for the chapter 5.20 task: questions about a
model as parametrised queries."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_full  # noqa: E402
import tables  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
COMMON = "Pset_DoorCommon"


@pytest.fixture(scope="module")
def model():
    return clinic_full.build()


@pytest.fixture
def db(model):
    return tables.load(model)


def test_doors_on_a_storey(db):
    assert task.doors_on(db, "Ground") == [
        f"D-0{i}" for i in range(1, 8)
    ]
    assert len(task.doors_on(db, "First")) == 7


def test_a_storey_that_does_not_exist(db):
    assert task.doors_on(db, "Roof") == []
    assert task.doors_on(db, "Ground' OR '1'='1") == []


def test_elements_having_a_text_value(db):
    assert task.having(db, COMMON, "FireRating", "EI 30") == [
        "D-06",
        "D-08",
    ]
    assert task.having(
        db, "Pset_WallCommon", "FireRating", "EI 60"
    ) == ["PW-14", "PW-G4"]


def test_elements_having_a_boolean_value(db):
    assert task.having(db, COMMON, "SelfClosing", True) == [
        "D-08",
        "D-11",
    ]
    assert len(task.having(db, COMMON, "SelfClosing", False)) == 12
    assert task.having(db, COMMON, "FireExit", True) == ["D-01", "D-14"]


def test_the_set_matters(db):
    assert task.having(db, "Pset_WallCommon", "SelfClosing", True) == []
    assert (
        len(task.having(db, "Pset_WallCommon", "IsExternal", True)) == 8
    )


def test_rooms_containing_a_text(db):
    assert task.rooms_containing(db, "Stair") == ["Stair 1", "Stair G"]
    assert task.rooms_containing(db, "Consult 2") == ["Consult 2"]
    assert task.rooms_containing(db, "Garage") == []


def test_a_name_with_an_apostrophe(db):
    db.execute(
        "UPDATE space SET name = ? WHERE name = 'Staff'",
        ("Nurses' station",),
    )
    assert task.rooms_containing(db, "Nurses' st") == [
        "Nurses' station"
    ]
    assert task.rooms_containing(db, "'") == ["Nurses' station"]


def test_text_that_looks_like_sql_or_a_pattern(db):
    db.execute(
        "UPDATE space SET name = '50% store_A' WHERE name = 'Store'"
    )
    assert task.rooms_containing(db, "x' OR 'a' = 'a") == []
    assert task.rooms_containing(db, "%") == ["50% store_A"]
    assert task.rooms_containing(db, "_") == ["50% store_A"]


def test_area_by_zone(db):
    assert task.area_by_zone(db) == [
        ("Clinical", 50.0),
        ("Public", 45.0),
        ("Escape", 18.0),
        ("Staff", 18.0),
        (None, 16.0),
    ]


def test_area_by_zone_with_a_minimum(db):
    assert task.area_by_zone(db, 18.0) == [
        ("Clinical", 50.0),
        ("Public", 45.0),
        ("Escape", 18.0),
        ("Staff", 18.0),
    ]
    assert task.area_by_zone(db, 100.0) == []


def test_uncoded(db):
    assert task.uncoded(db, "IfcWindow") == ["W-G5", "W-G6"]
    assert task.uncoded(db, "IfcDoor") == []
    assert task.uncoded(db, "IfcBuildingElementProxy") == [
        "Object 12",
        "Object 13",
    ]


def test_nothing_is_written(db):
    before = db.total_changes
    task.doors_on(db, "Ground")
    task.having(db, COMMON, "SelfClosing", True)
    task.rooms_containing(db, "'; DROP TABLE space; --")
    task.area_by_zone(db)
    task.uncoded(db, "IfcWall")
    assert db.total_changes == before
    assert db.execute("SELECT COUNT(*) FROM space").fetchone()[0] == 11
