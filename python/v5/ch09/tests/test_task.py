"""Acceptance tests for the chapter 5.9 task: classification codes
with their source, and a lookup that respects the code tree."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell.api
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_class  # noqa: E402
from sections import SECTIONS  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
UNI = clinic_class.SYSTEM
GENERAL_FIRST = {
    "EF_25": "walls",
    "EF_25_30": "openings",
    "EF_25_30_25": "doors",
}
SPECIFIC_FIRST = dict(reversed(list(GENERAL_FIRST.items())))


@pytest.fixture(scope="module")
def clinic():
    return clinic_class.build()


@pytest.fixture
def fresh():
    return clinic_class.build()


def named(model, name):
    return next(e for e in model.by_type("IfcRoot") if e.Name == name)


def tag(model, products, system, code):
    for c in model.by_type("IfcClassification"):
        if c.Name == system:
            break
    else:
        c = ifcopenshell.api.run(
            "classification.add_classification",
            model,
            classification=system,
        )
    ifcopenshell.api.run(
        "classification.add_reference",
        model,
        products=products,
        identification=code,
        name=code,
        classification=c,
    )


def test_a_code_from_the_type(clinic):
    assert task.code_of(named(clinic, "D-08"), UNI) == (
        "EF_25_30_25",
        "type",
    )


def test_an_own_code_no_code_and_another_system(clinic):
    assert task.code_of(named(clinic, "EW-G1"), UNI) == (
        "EF_25_10_25",
        "own",
    )
    assert task.code_of(named(clinic, "Object 12"), UNI) is None
    assert task.code_of(named(clinic, "EW-G1"), "OmniClass") is None


def test_own_wins_over_type(fresh):
    door = named(fresh, "D-08")
    tag(fresh, [door], UNI, "EF_25_30")
    assert task.code_of(door, UNI) == ("EF_25_30", "own")
    assert task.code_of(named(fresh, "D-11"), UNI) == (
        "EF_25_30_25",
        "type",
    )


def test_two_systems_on_one_element(fresh):
    door = named(fresh, "D-08")
    tag(fresh, [door.IsTypedBy[0].RelatingType], "Office", "D1")
    assert task.code_of(door, "Office") == ("D1", "type")
    assert task.code_of(door, UNI) == ("EF_25_30_25", "type")


def test_lookup_of_a_key_itself():
    assert task.lookup(GENERAL_FIRST, "EF_25") == "walls"
    assert task.lookup(GENERAL_FIRST, "EF_25_30_25") == "doors"


def test_the_longest_key_wins():
    assert task.lookup(GENERAL_FIRST, "EF_25_30_97") == "openings"
    assert task.lookup(GENERAL_FIRST, "EF_25_30_25_10") == "doors"
    assert task.lookup(GENERAL_FIRST, "EF_25_10_40") == "walls"


def test_the_order_of_the_table_does_not_matter():
    for code in ("EF_25_30_97", "EF_25_30_25", "EF_25_10_40", "EF_25"):
        assert task.lookup(SPECIFIC_FIRST, code) == task.lookup(
            GENERAL_FIRST, code
        ), code
    assert task.lookup(SPECIFIC_FIRST, "EF_25_30_25_10") == "doors"


def test_whole_segments_only():
    assert task.lookup(SPECIFIC_FIRST, "EF_250_10") is None
    assert task.lookup(SPECIFIC_FIRST, "EF_25_300") == "walls"
    assert task.lookup({"EF_2": "x"}, "EF_25") is None
    assert task.lookup({"21-02": "x"}, "21-02-10", "-") == "x"


def test_no_key_covers_the_code():
    assert task.lookup(SPECIFIC_FIRST, "EF_30") is None
    assert task.lookup(SPECIFIC_FIRST, "EF") is None
    assert task.lookup({}, "EF_25") is None


def test_rollup(clinic):
    assert task.rollup(clinic, UNI, 1) == {
        "EF_25": 42,
        "EF_30": 3,
        "EF_35": 1,
        None: 4,
    }
    assert task.rollup(clinic, UNI, 2) == {
        "EF_25_10": 18,
        "EF_25_30": 24,
        "EF_30": 3,
        "EF_35_10": 1,
        None: 4,
    }


def test_sections(clinic):
    assert task.sections(clinic, UNI, SECTIONS) == {
        "O1 Openings": 10,
        "O2 Doors": 14,
        "S1 Stairs and ramps": 1,
        "W1 Walls": 10,
        "W2 External walls": 8,
        None: 7,
    }


def test_sections_after_the_table_and_the_model_are_completed(fresh):
    table = dict(SECTIONS, EF_30="F1 Floors and roofs")
    late = [named(fresh, "W-G5"), named(fresh, "W-G6")]
    tag(fresh, late, UNI, "EF_25_30_97")
    got = task.sections(fresh, UNI, table)
    assert got["O1 Openings"] == 12 and got["F1 Floors and roofs"] == 3
    assert got[None] == 2
    assert task.sections(fresh, UNI, {}) == {None: 50}
