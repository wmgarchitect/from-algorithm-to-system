"""Acceptance tests for the chapter 1.9 task. Do not change them.

The first four check the rule. The last four check YOUR tests in
tests/test_my_rule.py: they must pass on your rule and fail on each
broken version in mutants/.
"""

import os
import subprocess
import sys

import pytest

from ifc_auditor import Element, Rule, audit
from task import RequiredPropertyRule

DOOR_RATING = RequiredPropertyRule("IfcDoor", "FireRating")


def test_it_is_a_rule():
    assert isinstance(DOOR_RATING, Rule)
    assert DOOR_RATING.id == "required_property"


def test_missing_property_is_reported():
    door = Element("D1", "IfcDoor", "L00", {})
    assert DOOR_RATING.check(door) == "missing FireRating"


def test_other_types_are_ignored():
    assert DOOR_RATING.check(Element("W1", "IfcWall", "L00")) is None


def test_star_matches_every_type():
    rule = RequiredPropertyRule("*", "Phase", id="phase")
    raw = [
        {"id": "W1", "type": "IfcWall", "pset": {"Phase": "New"}},
        {"id": "S1", "type": "IfcSlab"},
    ]
    issues = audit(raw, rules=[rule])
    assert [(i.element_id, i.message) for i in issues] == [
        ("S1", "missing Phase")
    ]


def run_my_tests(impl: str) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, RULE_IMPL=impl)
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-p",
            "no:cacheprovider",
            "tests/test_my_rule.py",
        ],
        capture_output=True,
        text=True,
        env=env,
    )


def test_your_tests_exist_and_pass_on_your_rule():
    result = run_my_tests("task")
    assert result.returncode == 0, result.stdout
    assert " passed" in result.stdout


@pytest.mark.parametrize(
    "mutant",
    [
        "mutants.mutant_falsy",
        "mutants.mutant_empty_text",
        "mutants.mutant_message",
    ],
)
def test_your_tests_catch_the_broken_version(mutant):
    result = run_my_tests(mutant)
    assert " failed" in result.stdout, (
        f"your tests do not fail on {mutant}: add a test that does"
    )
