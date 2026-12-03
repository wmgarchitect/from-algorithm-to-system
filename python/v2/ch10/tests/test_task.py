"""Acceptance tests for the chapter 2.10 task: missing properties."""

import os
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
missing_props = task.missing_props
summary = task.summary

REQUIRED = {
    "Wall": {"FireRating", "IsExternal", "LoadBearing"},
    "Door": {"FireRating", "Width"},
}


def el(guid, kind, **props):
    return {"guid": guid, "kind": kind, "props": props}


def model():
    return [
        el("w1", "Wall", FireRating="EI60", IsExternal=True),
        el(
            "w2",
            "Wall",
            FireRating="EI60",
            IsExternal=False,
            LoadBearing=True,
        ),
        el("d1", "Door", Width=900),
        el("d2", "Door"),
        el("s1", "Stair", Risers=17),
    ]


def test_wall_missing_one_property():
    gaps, _ = missing_props(model(), REQUIRED)
    assert gaps["w1"] == ["LoadBearing"]


def test_complete_element_not_listed():
    gaps, _ = missing_props(model(), REQUIRED)
    assert "w2" not in gaps


def test_gaps_sorted():
    gaps, _ = missing_props(model(), REQUIRED)
    assert gaps["d2"] == ["FireRating", "Width"]


def test_empty_string_counts_as_missing():
    gaps, _ = missing_props(
        [el("d9", "Door", FireRating="", Width=900)], REQUIRED
    )
    assert gaps == {"d9": ["FireRating"]}


def test_none_counts_as_missing():
    gaps, _ = missing_props(
        [
            el(
                "w9",
                "Wall",
                FireRating="EI30",
                IsExternal=None,
                LoadBearing=False,
            )
        ],
        REQUIRED,
    )
    assert gaps == {"w9": ["IsExternal"]}


def test_false_and_zero_are_values():
    gaps, _ = missing_props(
        [
            el(
                "w8",
                "Wall",
                FireRating="EI30",
                IsExternal=False,
                LoadBearing=0,
            )
        ],
        REQUIRED,
    )
    assert gaps == {}


def test_unknown_kind_collected():
    gaps, unknown = missing_props(model(), REQUIRED)
    assert unknown == {"Stair"}
    assert "s1" not in gaps


def test_whole_model():
    gaps, unknown = missing_props(model(), REQUIRED)
    assert gaps == {
        "w1": ["LoadBearing"],
        "d1": ["FireRating"],
        "d2": ["FireRating", "Width"],
    }


def test_summary_counts():
    gaps, _ = missing_props(model(), REQUIRED)
    assert summary(gaps) == {
        "LoadBearing": 1,
        "FireRating": 2,
        "Width": 1,
    }


def test_summary_adds_up():
    gaps, _ = missing_props(model(), REQUIRED)
    assert sum(summary(gaps).values()) == sum(
        len(v) for v in gaps.values()
    )


def test_duplicate_guid_raises():
    data = model() + [el("w1", "Wall")]
    with pytest.raises(ValueError, match="w1"):
        missing_props(data, REQUIRED)


def test_linear_time_on_a_large_model():
    data = [el(f"g{i}", "Door", Width=900) for i in range(200_000)]
    start = time.perf_counter()
    gaps, _ = missing_props(data, REQUIRED)
    assert len(gaps) == 200_000
    assert time.perf_counter() - start < 3.0
