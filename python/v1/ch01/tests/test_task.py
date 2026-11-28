"""Acceptance cases for the chapter 1.1 task."""
import copy

from task import snapshot_by_storey


def model():
    return [
        {"id": "W1", "type": "IfcWall", "storey": "L01",
         "pset": {"FireRating": "REI60"}},
        {"id": "D1", "type": "IfcDoor", "storey": "L02",
         "pset": {"FireRating": "EI30"}},
        {"id": "W2", "type": "IfcWall", "storey": "L01",
         "pset": {"FireRating": "REI90"}},
        {"id": "S1", "type": "IfcSlab", "pset": {}},
        {"id": "B1", "type": "IfcBeam", "storey": "",
         "pset": {}},
    ]


def test_groups_by_storey_in_model_order():
    snap = snapshot_by_storey(model())
    assert [e["id"] for e in snap["L01"]] == ["W1", "W2"]
    assert [e["id"] for e in snap["L02"]] == ["D1"]


def test_missing_or_empty_storey_goes_to_unassigned():
    snap = snapshot_by_storey(model())
    assert [e["id"] for e in snap["UNASSIGNED"]] == ["S1", "B1"]


def test_later_edits_to_the_model_do_not_reach_the_snapshot():
    elements = model()
    snap = snapshot_by_storey(elements)
    elements[0]["pset"]["FireRating"] = "REI120"
    elements[0]["storey"] = "L09"
    assert snap["L01"][0]["pset"]["FireRating"] == "REI60"
    assert snap["L01"][0]["storey"] == "L01"


def test_edits_to_the_snapshot_do_not_reach_the_model():
    elements = model()
    snap = snapshot_by_storey(elements)
    snap["L02"][0]["pset"]["FireRating"] = "none"
    assert elements[1]["pset"]["FireRating"] == "EI30"


def test_input_is_not_changed():
    elements = model()
    before = copy.deepcopy(elements)
    snapshot_by_storey(elements)
    assert elements == before


def test_empty_model_gives_empty_snapshot():
    assert snapshot_by_storey([]) == {}
