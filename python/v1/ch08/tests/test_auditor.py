import subprocess
import sys

import pytest

from ifc_auditor import (
    DEFAULT_RULES,
    DoorWidthRule,
    Element,
    InvalidElement,
    Issue,
    Rule,
    audit,
    load_model,
)


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", *args], capture_output=True, text=True
    )


def test_mypy_strict_passes_on_the_package():
    result = run("mypy")
    assert result.returncode == 0, result.stdout


def test_ruff_check_and_format_pass_on_the_package():
    assert (
        run("ruff", "check", "--no-cache", "ifc_auditor").returncode
        == 0
    )
    fmt = run("ruff", "format", "--no-cache", "--check", "ifc_auditor")
    assert fmt.returncode == 0, fmt.stdout


def test_text_width_is_reported_not_crashed():
    door = Element("D4", "IfcDoor", "L01", {"Width": "850"})
    assert DoorWidthRule().check(door) == (
        "Width is not a number: '850'"
    )
    assert DoorWidthRule().check(
        Element("D5", "IfcDoor", "L01", {"Width": True})
    ) == ("Width is not a number: True")


def test_nested_property_values_are_invalid():
    raw = {"id": "W1", "type": "IfcWall", "pset": {"Layers": [1, 2]}}
    with pytest.raises(InvalidElement) as info:
        Element.from_dict(raw)
    assert info.value.problems == [
        "property 'Layers' is not a simple value"
    ]


def test_rules_still_follow_the_protocol():
    assert all(isinstance(rule, Rule) for rule in DEFAULT_RULES)


def test_sample_model_audit():
    issues = audit(load_model("models/small_office.json"))
    assert (
        Issue("D4", "door_width", "Width is not a number: '850'")
        in issues
    )
    assert not [i for i in issues if i.rule == "rule_error"]
