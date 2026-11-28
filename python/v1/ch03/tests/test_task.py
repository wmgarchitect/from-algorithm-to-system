"""Acceptance tests for the chapter 1.3 task. Do not change them."""
import copy

from task import storey_summary

ELEMENTS = [
    {"id": "W1", "type": "IfcWall", "storey": "L00"},
    {"id": "D1", "type": "IfcDoor", "storey": "L00"},
    {"id": "W2", "type": "IfcWall", "storey": " l01"},
    {"id": "S1", "type": "IfcSlab", "storey": "L01"},
    {"id": "C1", "type": "IfcColumn", "storey": "L02"},
    {"id": "X1", "type": "IfcWall", "storey": ""},
    {"id": "X2", "type": "IfcWall"},
]

ISSUES = [
    ("D1", "check_door_width", "Width 850 below 900"),
    ("D1", "check_fire_rating", "missing FireRating"),
    ("S1", "check_fire_rating", "missing FireRating"),
    ("W2", "check_fire_rating", "missing FireRating"),
    ("X1", "check_storey", "no storey"),
    ("X2", "check_storey", "no storey"),
]


def test_every_storey_with_elements_is_listed():
    result = storey_summary(ELEMENTS, ISSUES)
    assert set(result) == {"L00", "L01", "L02", "UNASSIGNED"}
    assert result["L02"] == {"elements": 1, "issues": 0, "worst": None}


def test_elements_and_issues_are_counted_per_storey():
    result = storey_summary(ELEMENTS, ISSUES)
    assert result["L00"]["elements"] == 2
    assert result["L00"]["issues"] == 2
    assert result["L01"] == {"elements": 2, "issues": 2,
                             "worst": "check_fire_rating"}


def test_storey_names_are_tidied_and_blanks_unassigned():
    result = storey_summary(ELEMENTS, ISSUES)
    assert "l01" not in result and " l01" not in result
    assert result["UNASSIGNED"] == {"elements": 2, "issues": 2,
                                    "worst": "check_storey"}


def test_worst_rule_ties_go_to_the_first_name_in_order():
    result = storey_summary(ELEMENTS, ISSUES)
    assert result["L00"]["worst"] == "check_door_width"
    issues = [("W1", "check_z", "z"), ("D1", "check_a", "a")]
    assert storey_summary(ELEMENTS, issues)["L00"]["worst"] == "check_a"


def test_issues_for_unknown_ids_go_under_unknown():
    issues = ISSUES + [("Q9", "check_storey", "no storey")]
    result = storey_summary(ELEMENTS, issues)
    assert result["UNKNOWN"] == {"elements": 0, "issues": 1,
                                 "worst": "check_storey"}


def test_storeys_come_in_sorted_order():
    issues = ISSUES + [("Q9", "check_storey", "no storey")]
    result = storey_summary(ELEMENTS, issues)
    assert list(result) == ["L00", "L01", "L02", "UNASSIGNED",
                            "UNKNOWN"]


def test_inputs_are_not_changed():
    elements, issues = copy.deepcopy(ELEMENTS), list(ISSUES)
    storey_summary(elements, issues)
    assert elements == ELEMENTS and issues == ISSUES


def test_empty_model_gives_empty_summary():
    assert storey_summary([], []) == {}
