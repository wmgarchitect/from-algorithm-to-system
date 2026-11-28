import copy
from functools import partial

from auditor import (MODEL, audit, check_door_width, check_fire_rating,
                     check_storey, format_report)


def test_fire_rating_rule():
    wall = {"id": "W9", "type": "IfcWall", "pset": {}}
    column = {"id": "C9", "type": "IfcColumn"}
    assert check_fire_rating(wall) == "W9: missing FireRating"
    assert check_fire_rating(column) is None


def test_door_width_default_and_custom():
    door = {"id": "D9", "type": "IfcDoor", "pset": {"Width": 900}}
    assert check_door_width(door) is None
    assert check_door_width(door, min_width=1000) == (
        "D9: Width 900 below 1000")


def test_door_without_width_is_reported():
    door = {"id": "D9", "type": "IfcDoor", "pset": {}}
    assert check_door_width(door) == "D9: missing Width"


def test_storey_rule():
    assert check_storey({"id": "S9", "storey": ""}) == "S9: no storey"
    assert check_storey({"id": "S9", "storey": "L02"}) is None


def test_audit_runs_the_rules_it_is_given():
    strict = partial(check_door_width, min_width=1050)
    assert audit(MODEL, rules=[strict]) == [
        "D1: Width 850 below 1050", "D2: Width 1000 below 1050"]
    assert audit(MODEL, rules=[]) == []


def test_audit_leaves_the_model_untouched():
    before = copy.deepcopy(MODEL)
    audit(MODEL)
    assert MODEL == before


def test_rules_return_and_do_not_print(capsys):
    audit(MODEL)
    assert capsys.readouterr().out == ""


def test_format_report():
    assert format_report([]) == "No issues found."
    assert format_report(["A", "B"]) == "2 issue(s):\n- A\n- B"
