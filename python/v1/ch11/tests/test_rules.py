"""Every rule, case by case."""

import pytest

from ifc_auditor import (
    DEFAULT_RULES,
    DoorWidthRule,
    FireRatingRule,
    KnownStoreyRule,
    Rule,
    StoreyRule,
)


def test_default_rules_follow_the_protocol():
    assert all(isinstance(rule, Rule) for rule in DEFAULT_RULES)


@pytest.mark.parametrize(
    ("element_type", "pset", "expected"),
    [
        ("IfcWall", {"FireRating": "REI60"}, None),
        ("IfcWall", {}, "missing FireRating"),
        ("IfcDoor", {"FireRating": ""}, "missing FireRating"),
        ("IfcColumn", {}, None),
    ],
)
def test_fire_rating(make_element, element_type, pset, expected):
    element = make_element(element_type, **pset)
    assert FireRatingRule().check(element) == expected


@pytest.mark.parametrize(
    ("width", "expected"),
    [
        (900, None),
        (850, "Width 850 below 900"),
        (0, "Width 0 below 900"),
        (None, "missing Width"),
        ("850", "Width is not a number: '850'"),
        (True, "Width is not a number: True"),
    ],
)
def test_door_width(make_element, width, expected):
    door = make_element("IfcDoor", Width=width)
    assert DoorWidthRule().check(door) == expected


def test_door_width_setting(make_element):
    door = make_element("IfcDoor", Width=950)
    assert DoorWidthRule(min_width=1000).check(door) == (
        "Width 950 below 1000"
    )


def test_storey_rule(make_element):
    assert StoreyRule().check(make_element(storey="")) == "no storey"
    assert StoreyRule().check(make_element(storey="L00")) is None


class TestKnownStorey:
    rule = KnownStoreyRule(frozenset({"L00", "L01"}))

    def test_known_storey_passes(self, make_element):
        assert self.rule.check(make_element(storey="L01")) is None

    def test_unknown_storey_is_reported(self, make_element):
        assert self.rule.check(make_element(storey="L07")) == (
            "unknown storey 'L07'"
        )

    def test_missing_storey_is_left_to_the_storey_rule(
        self, make_element
    ):
        assert self.rule.check(make_element(storey="")) is None

    def test_configured_names_are_tidied(self, make_element):
        rule = KnownStoreyRule(frozenset({" l02 "}))
        assert rule.check(make_element(storey="L02")) is None
