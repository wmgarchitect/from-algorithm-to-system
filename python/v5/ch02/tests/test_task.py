"""Acceptance tests for the chapter 5.2 task: writing STEP text and
renumbering a file."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from step import (  # noqa: E402
    DERIVED,
    Enum,
    Instance,
    Ref,
    Typed,
    dangling,
    parse_line,
    read,
)

task = import_module(os.environ.get("TASK_MODULE", "task"))
CLINIC = read((HERE / "clinic.ifc").read_text())[1]


def test_nothing_derived_and_booleans():
    assert [
        task.write_value(v) for v in (None, DERIVED, True, False)
    ] == ["$", "*", ".T.", ".F."]


def test_enumerations_and_references():
    assert task.write_value(Enum("ELEMENT")) == ".ELEMENT."
    assert task.write_value(Ref(31)) == "#31"


def test_plain_strings():
    assert task.write_value("First") == "'First'"
    assert task.write_value("") == "''"
    assert task.write_value("D-11, store") == "'D-11, store'"


def test_an_apostrophe_is_doubled():
    assert task.write_value("St Mary's") == "'St Mary''s'"
    assert task.write_value("'") == "''''"


def test_integers_and_reals():
    assert task.write_value(3) == "3"
    assert task.write_value(3200.0) == "3200."
    assert task.write_value(0.25) == "0.25"
    assert task.write_value(-1.5) == "-1.5"
    assert task.write_value(-7) == "-7"


def test_lists():
    assert task.write_value([Ref(30), Ref(31)]) == "(#30,#31)"
    assert task.write_value([]) == "()"
    assert task.write_value([[1, 2], [None]]) == "((1,2),($))"


def test_typed_values():
    assert task.write_value(Typed("IFCLABEL", "EI 30")) == (
        "IFCLABEL('EI 30')"
    )
    assert (
        task.write_value(Typed("IFCBOOLEAN", True)) == "IFCBOOLEAN(.T.)"
    )
    assert task.write_value(Typed("IFCLENGTHMEASURE", 900.0)) == (
        "IFCLENGTHMEASURE(900.)"
    )


def test_other_values_are_refused():
    for bad in ({"a": 1}, (1, 2), object()):
        with pytest.raises(TypeError):
            task.write_value(bad)


def test_a_line():
    inst = Instance(
        13,
        "IFCRELAGGREGATES",
        [
            "1xRbQEsQPIkO5aIay_8Ou3",
            None,
            None,
            None,
            Ref(10),
            [Ref(11)],
        ],
    )
    assert task.write_line(inst) == (
        "#13=IFCRELAGGREGATES('1xRbQEsQPIkO5aIay_8Ou3',"
        "$,$,$,#10,(#11));"
    )


def test_the_clinic_survives_a_round_trip():
    for inst in CLINIC.values():
        line = task.write_line(inst)
        assert line.endswith(";")
        assert parse_line(line[:-1]) == inst, inst.id


def test_renumber():
    before = repr(CLINIC)
    new = task.renumber(CLINIC)
    assert list(new) == list(range(1, 19))
    assert all(i == inst.id for i, inst in new.items())
    assert new[11].entity == "IFCDOORTYPE"
    assert new[11].args[5] == [Ref(10)]
    assert new[14].args[4:] == [[Ref(12), Ref(13)], Ref(11)]
    assert new[13].args[2] == "D-11, store"
    assert dangling(new) == [] and repr(CLINIC) == before


def test_renumber_from_a_start_and_with_a_gap():
    new = task.renumber(CLINIC, start=100)
    assert min(new) == 100 and max(new) == 117
    assert new[101].args == [[Ref(100)]]
    typed = {
        1: Instance(1, "A", [Typed("T", [Ref(5)])]),
        5: Instance(5, "B", []),
    }
    assert task.renumber(typed)[1].args == [Typed("T", [Ref(2)])]
    broken = {1: Instance(1, "A", [[Ref(9)]])}
    with pytest.raises(ValueError):
        task.renumber(broken)
