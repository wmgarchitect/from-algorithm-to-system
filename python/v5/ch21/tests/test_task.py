"""Acceptance tests for the chapter 5.21 task: references that
almost match."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_full  # noqa: E402
import cobie  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
TYPES = ["Single 900", "Access 1000", "Fire 1000", "Double 1800"]


@pytest.fixture(scope="module")
def model():
    return clinic_full.build()


@pytest.fixture
def book(model):
    return cobie.from_model(model)


def component(book, name):
    return next(r for r in book["Component"] if r["Name"] == name)


def test_key_spaces_and_case():
    assert task.key("  Fire   1000 ") == "fire 1000"
    assert task.key("FIRE\t1000") == task.key("fire 1000")
    assert task.key("Straße") == task.key("STRASSE")
    assert task.key("Fire 1000") != task.key("Fire1000")


def test_key_unicode_forms():
    assert task.key("Fire\u00a01000") == "fire 1000"  # no-break space
    assert task.key("\uff37-12") == "w-12"  # full-width W
    assert task.key("Cafe\u0301") == task.key("Caf\u00e9")


def test_duplicates_none(book):
    assert task.duplicates(cobie.names(book, "Component")) == []
    assert task.duplicates([]) == []


def test_duplicates_found():
    names = ["W-12", "D-01", "w-12", "W-12 ", "D-02", "D-01"]
    assert task.duplicates(names) == [
        ["D-01", "D-01"],
        ["W-12", "W-12 ", "w-12"],
    ]


def test_resolve_exact_and_empty():
    assert task.resolve("Fire 1000", TYPES) == ("exact", "Fire 1000")
    assert task.resolve("n/a", TYPES) == ("empty", None)
    assert task.resolve("", TYPES) == ("empty", None)


def test_resolve_near():
    assert task.resolve("Fire  1000", TYPES) == ("near", "Fire 1000")
    assert task.resolve("fire 1000 ", TYPES) == ("near", "Fire 1000")
    assert task.resolve("DOUBLE 1800", TYPES) == ("near", "Double 1800")


def test_resolve_missing():
    assert task.resolve("Fire 1000-60", TYPES) == ("missing", None)
    assert task.resolve("Fire1000", TYPES) == ("missing", None)
    assert task.resolve("Fire 1000", []) == ("missing", None)


def test_exact_wins_over_near_and_near_is_the_first():
    names = ["w-12", "W-12", "W-12 "]
    assert task.resolve("W-12", names) == ("exact", "W-12")
    assert task.resolve("W-12  ", names) == ("near", "W-12")
    assert task.resolve(" w-12", ["w-12", "W-12 "]) == ("near", "W-12 ")


def test_broken_in_the_model_book(book):
    found = task.broken(book)
    assert len(found) == 25
    assert {f[4] for f in found} == {"empty"}
    assert found[0] == (
        "Component",
        "D-12",
        "Space",
        "n/a",
        "empty",
        None,
    )
    assert sum(f[2] == "TypeName" for f in found) == 12


def test_broken_reports_a_near_miss(book):
    component(book, "D-06")["TypeName"] = "fire 1000"
    found = [f for f in task.broken(book) if f[4] != "empty"]
    assert found == [
        (
            "Component",
            "D-06",
            "TypeName",
            "fire 1000",
            "near",
            "Fire 1000",
        )
    ]


def test_broken_reads_lists(book):
    component(book, "D-02")["Space"] = "Lobby,wc , Kitchen"
    found = [f for f in task.broken(book) if f[1] == "D-02"]
    assert found == [
        ("Component", "D-02", "Space", "Kitchen", "missing", None),
        ("Component", "D-02", "Space", "wc", "near", "WC"),
    ]


def test_broken_covers_every_reference(book):
    book["Space"][0]["FloorName"] = "GROUND"
    book["Zone"][0]["SpaceNames"] = "Lobby "
    book["Floor"][1]["CreatedBy"] = "BIM@clinic.example"
    book["Type"][0]["CreatedBy"] = "someone@else.example"
    found = [
        f[:1] + f[2:] for f in task.broken(book) if f[4] != "empty"
    ]
    assert found == [
        (
            "Floor",
            "CreatedBy",
            "BIM@clinic.example",
            "near",
            "bim@clinic.example",
        ),
        ("Space", "FloorName", "GROUND", "near", "Ground"),
        ("Type", "CreatedBy", "someone@else.example", "missing", None),
    ]
