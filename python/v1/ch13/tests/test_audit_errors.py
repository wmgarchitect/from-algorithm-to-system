"""The failure paths that the coverage report showed untested."""

import pytest

from ifc_auditor import Element, InvalidElement, Issue, audit


class BrokenRule:
    id = "broken"

    def check(self, element: Element) -> str | None:
        raise KeyError("Width")


def test_failing_rule_becomes_an_issue():
    issues = audit([{"id": "W1", "type": "IfcWall"}], [BrokenRule()])
    assert issues == [
        Issue("W1", "rule_error", "broken failed: KeyError: 'Width'")
    ]


def test_strict_mode_raises():
    with pytest.raises(KeyError):
        audit(
            [{"id": "W1", "type": "IfcWall"}],
            [BrokenRule()],
            strict=True,
        )
    with pytest.raises(InvalidElement):
        audit(["W9"], strict=True)


def test_nested_property_is_invalid():
    with pytest.raises(InvalidElement, match="not a simple value"):
        Element.from_dict(
            {"id": "W1", "type": "IfcWall", "pset": {"Layers": [1]}}
        )
