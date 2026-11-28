"""The tests written before the rule; run against tdd/first_try.py."""

from first_try import KnownStoreyRule

from ifc_auditor import Element

RULE = KnownStoreyRule(frozenset({"L00", "L01"}))


def test_known_storey_passes():
    assert RULE.check(Element("W1", "IfcWall", "L01")) is None


def test_unknown_storey_is_reported():
    assert RULE.check(Element("W1", "IfcWall", "L07")) == (
        "unknown storey 'L07'"
    )


def test_missing_storey_is_left_to_the_storey_rule():
    assert RULE.check(Element("W1", "IfcWall", "")) is None
