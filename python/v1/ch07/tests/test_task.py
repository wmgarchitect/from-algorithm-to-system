"""Acceptance tests for the chapter 1.7 task. Do not change them."""
import dataclasses

import pytest

from ifc_auditor import Element, Issue, Rule, audit
from task import SpaceAreaRule

MINIMA = {"Office": 9.0, "Meeting": 12.0}


def space(usage=None, area=None, sid="R101"):
    pset = {}
    if usage is not None:
        pset["Usage"] = usage
    if area is not None:
        pset["Area"] = area
    return Element(sid, "IfcSpace", "L01", pset)


def test_it_is_a_rule_with_the_right_id():
    rule = SpaceAreaRule(MINIMA)
    assert isinstance(rule, Rule)
    assert rule.id == "space_area"


def test_other_elements_are_ignored():
    wall = Element("W1", "IfcWall", "L01", {"Area": 1.0})
    assert SpaceAreaRule(MINIMA).check(wall) is None


def test_small_space_is_reported():
    rule = SpaceAreaRule(MINIMA)
    assert rule.check(space("Office", 7.5)) == (
        "Area 7.5 m2 below 9.0 for Office")
    assert rule.check(space("Office", 9.0)) is None
    assert rule.check(space("Meeting", 11.99)) == (
        "Area 11.99 m2 below 12.0 for Meeting")


def test_usage_without_a_minimum_passes():
    assert SpaceAreaRule(MINIMA).check(space("Storage", 2.0)) is None


def test_missing_values_are_reported():
    rule = SpaceAreaRule(MINIMA)
    assert rule.check(space(usage="Office")) == "missing Area"
    assert rule.check(space(area=20.0)) == "missing Usage"


def test_rule_is_frozen_and_keeps_its_own_copy_of_the_minima():
    minima = dict(MINIMA)
    rule = SpaceAreaRule(minima)
    with pytest.raises(dataclasses.FrozenInstanceError):
        rule.min_areas = {}
    minima["Office"] = 20.0
    assert rule.check(space("Office", 10.0)) is None


def test_repr_and_equality_show_the_settings():
    rule = SpaceAreaRule({"Office": 9.0})
    assert repr(rule) == (
        "SpaceAreaRule(min_areas={'Office': 9.0}, id='space_area')")
    assert rule == SpaceAreaRule({"Office": 9.0})


def test_it_works_inside_audit():
    raw = [{"id": "R1", "type": "IfcSpace", "storey": "L01",
            "pset": {"Usage": "Office", "Area": 8.0}}]
    assert audit(raw, rules=[SpaceAreaRule(MINIMA)]) == [
        Issue("R1", "space_area", "Area 8.0 m2 below 9.0 for Office")]
