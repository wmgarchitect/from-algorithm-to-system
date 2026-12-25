"""Acceptance tests for the chapter 5.1 task: effective properties,
a schedule that splits on overrides, and the list of overrides."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from bim import Model  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture
def model():
    m = Model()
    fire = m.add_type(
        "Door",
        "Fire 1000",
        width=1.0,
        fire_rating="EI 30",
        self_closing=True,
        undercut=3,
    )
    single = m.add_type(
        "Door",
        "Single 900",
        width=0.9,
        fire_rating="",
        self_closing=False,
        undercut=10,
    )
    m.add_type("Window", "W 1200", width=1.2)
    m.add("Door", "D-04", single)
    m.add("Door", "D-02", single, finish="oak")
    m.add("Door", "D-01", fire)
    m.add("Door", "D-03", fire, fire_rating="EI 60")
    m.add("Door", "D-05", fire, self_closing=False)
    m.add("Door", "D-06", fire, undercut=0, fire_rating="")
    m.add("Door", "D-07", None, width=2.4)
    m.add(
        "Window",
        "W-01",
        m.types[
            next(
                g for g, t in m.types.items() if t.category == "Window"
            )
        ],
    )
    return m


def door(model, mark):
    return next(e for e in model.of("Door") if e.name == mark)


def test_type_values_reach_the_element(model):
    assert task.effective(model, door(model, "D-01").guid) == {
        "width": 1.0,
        "fire_rating": "EI 30",
        "self_closing": True,
        "undercut": 3,
    }


def test_own_value_wins_and_own_extras_are_kept(model):
    assert (
        task.effective(model, door(model, "D-03").guid)["fire_rating"]
        == "EI 60"
    )
    oak = task.effective(model, door(model, "D-02").guid)
    assert oak["finish"] == "oak" and oak["width"] == 0.9


def test_element_without_type(model):
    assert task.effective(model, door(model, "D-07").guid) == {
        "width": 2.4
    }


def test_false_is_a_value(model):
    values = task.effective(model, door(model, "D-05").guid)
    assert values["self_closing"] is False


def test_zero_and_empty_text_are_values(model):
    values = task.effective(model, door(model, "D-06").guid)
    assert values["undercut"] == 0 and values["fire_rating"] == ""


def test_unknown_guid_and_no_shared_state(model):
    with pytest.raises(KeyError):
        task.effective(model, "no-such-guid")
    d = door(model, "D-01")
    task.effective(model, d.guid)["width"] = 9.9
    assert model.type_of(d).props["width"] == 1.0 and d.props == {}


def test_one_row_per_type(model):
    rows = task.schedule(model, "Door", ["width"])
    assert [(r["type"], r["count"], r["width"]) for r in rows] == [
        ("(no type)", 1, 2.4),
        ("Fire 1000", 4, 1.0),
        ("Single 900", 2, 0.9),
    ]
    assert rows[1]["marks"] == ["D-01", "D-03", "D-05", "D-06"]
    assert rows[2]["marks"] == ["D-02", "D-04"]


def test_an_override_in_a_column_splits_the_row(model):
    rows = [
        r
        for r in task.schedule(model, "Door", ["fire_rating"])
        if r["type"] == "Fire 1000"
    ]
    assert [(r["fire_rating"], r["marks"]) for r in rows] == [
        ("EI 30", ["D-01", "D-05"]),
        ("EI 60", ["D-03"]),
        ("", ["D-06"]),
    ]


def test_an_override_outside_the_columns_does_not_split(model):
    rows = task.schedule(model, "Door", ["width"])
    assert len(rows) == 3
    assert set(rows[1]) == {"type", "count", "marks", "width"}


def test_missing_columns_and_other_categories(model):
    rows = task.schedule(model, "Door", ["finish"])
    assert [(r["type"], r["finish"], r["count"]) for r in rows] == [
        ("(no type)", None, 1),
        ("Fire 1000", None, 4),
        ("Single 900", "oak", 1),
        ("Single 900", None, 1),
    ]
    assert task.schedule(model, "Window", ["width"]) == [
        {"type": "W 1200", "count": 1, "marks": ["W-01"], "width": 1.2}
    ]
    assert task.schedule(model, "Stair", ["width"]) == []


def test_a_false_override_splits_the_row(model):
    rows = [
        r
        for r in task.schedule(model, "Door", ["self_closing"])
        if r["type"] == "Fire 1000"
    ]
    assert [(r["self_closing"], r["marks"]) for r in rows] == [
        (True, ["D-01", "D-03", "D-06"]),
        (False, ["D-05"]),
    ]


def test_overrides(model):
    assert task.overrides(model, "Door") == [
        ("D-03", "fire_rating", "EI 30", "EI 60"),
        ("D-05", "self_closing", True, False),
        ("D-06", "fire_rating", "EI 30", ""),
        ("D-06", "undercut", 3, 0),
    ]
    assert task.overrides(model, "Window") == []
