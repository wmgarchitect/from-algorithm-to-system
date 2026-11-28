import dataclasses

import pytest

from ifc_auditor import (DEFAULT_RULES, DoorWidthRule, Element,
                         InvalidElement, Issue, Rule, audit, load_model)


def test_element_from_dict_cleans_and_copies():
    raw = {"id": "D1", "type": "IfcDoor", "storey": " l01",
           "pset": {"Width": 850}}
    element = Element.from_dict(raw)
    assert element == Element("D1", "IfcDoor", "L01", {"Width": 850})
    raw["pset"]["Width"] = 1000
    assert element.prop("Width") == 850


def test_element_from_dict_reports_all_problems():
    with pytest.raises(InvalidElement) as info:
        Element.from_dict({"type": 3, "storey": None}, 4)
    assert info.value.element_id == "#4"
    assert info.value.problems == ["missing id", "missing type",
                                   "storey is not text"]


def test_elements_and_issues_are_frozen():
    element = Element("W1", "IfcWall")
    with pytest.raises(dataclasses.FrozenInstanceError):
        element.storey = "L00"
    with pytest.raises(dataclasses.FrozenInstanceError):
        Issue("W1", "x", "y").message = "z"


def test_default_rules_follow_the_protocol():
    assert all(isinstance(rule, Rule) for rule in DEFAULT_RULES)
    assert [rule.id for rule in DEFAULT_RULES] == [
        "fire_rating", "door_width", "storey"]


def test_rule_settings_are_visible_and_comparable():
    assert repr(DoorWidthRule(1000)) == (
        "DoorWidthRule(min_width=1000, id='door_width')")
    assert DoorWidthRule(1000) == DoorWidthRule(min_width=1000)


def test_sample_model_audit_returns_issues():
    issues = audit(load_model("models/small_office.json"))
    assert issues[0] == Issue("#7", "invalid_element", "missing id")
    assert [i.rule for i in issues] == [
        "invalid_element", "door_width", "door_width", "storey",
        "fire_rating"]


def test_a_failing_rule_is_reported_with_its_id():
    class Broken:
        id = "broken"

        def check(self, element):
            raise KeyError("Width")

    (issue,) = audit([{"id": "W1", "type": "IfcWall"}],
                     rules=[Broken()])
    assert issue == Issue("W1", "rule_error",
                          "broken failed: KeyError: 'Width'")
