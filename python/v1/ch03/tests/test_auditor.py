import copy
from functools import partial

from auditor import (MODEL, audit, check_door_width, check_fire_rating,
                     check_storey, duplicate_id_issues, format_report,
                     summary)


def test_rules_return_messages_without_the_id():
    wall = {"id": "W9", "type": "IfcWall", "pset": {}}
    assert check_fire_rating(wall) == "missing FireRating"
    door = {"id": "D9", "type": "IfcDoor", "pset": {"Width": 800}}
    assert check_door_width(door) == "Width 800 below 900"
    assert check_storey({"id": "S9", "storey": ""}) == "no storey"


def test_duplicate_ids_are_reported_once_each():
    elements = [{"id": "A"}, {"id": "B"}, {"id": "A"}, {"id": "A"}]
    assert duplicate_id_issues(elements) == [
        ("A", "duplicate_id", "id used 3 times")]


def test_audit_returns_sorted_records():
    assert audit(MODEL) == [
        ("D1", "check_door_width", "Width 850 below 900"),
        ("D1", "duplicate_id", "id used 2 times"),
        ("D2", "check_fire_rating", "missing FireRating"),
        ("S1", "check_fire_rating", "missing FireRating"),
        ("S1", "check_storey", "no storey"),
    ]


def test_audit_with_chosen_rules():
    strict = partial(check_door_width, min_width=1050)
    strict.__name__ = "strict_doors"
    issues = audit(MODEL, rules=[strict])
    assert [i[1] for i in issues].count("strict_doors") == 3


def test_summary_counts_by_rule():
    counts = summary(audit(MODEL))
    assert counts["check_fire_rating"] == 2
    assert counts["check_door_width"] == 1
    assert counts["check_column"] == 0


def test_audit_leaves_the_model_untouched():
    before = copy.deepcopy(MODEL)
    audit(MODEL)
    assert MODEL == before


def test_format_report():
    assert format_report([]) == "No issues found."
    text = format_report([("W1", "check_storey", "no storey")])
    assert text == "1 issue(s)\n  check_storey: 1\n- W1: no storey"
