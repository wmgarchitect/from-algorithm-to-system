"""Acceptance tests for the chapter 1.8 task. Do not change them."""

import subprocess
import sys

import pytest

from ifc_auditor import Issue
from task import group_issues

ISSUES = [
    Issue("W2", "fire_rating", "missing FireRating"),
    Issue("D1", "door_width", "Width 850 below 900"),
    Issue("D3", "door_width", "missing Width"),
    Issue("D3", "storey", "no storey"),
]


def test_group_by_rule_keeps_input_order_within_groups():
    groups = group_issues(ISSUES, "rule")
    assert groups["door_width"] == [ISSUES[1], ISSUES[2]]
    assert list(groups) == ["door_width", "fire_rating", "storey"]


def test_group_by_element():
    groups = group_issues(ISSUES, "element_id")
    assert list(groups) == ["D1", "D3", "W2"]
    assert groups["D3"] == [ISSUES[2], ISSUES[3]]


def test_any_iterable_works_including_a_generator():
    groups = group_issues((i for i in ISSUES), "rule")
    assert sum(len(g) for g in groups.values()) == 4


def test_empty_input_gives_empty_dict():
    assert group_issues([], "rule") == {}


def test_unknown_grouping_is_refused_at_run_time():
    with pytest.raises(ValueError, match="storey"):
        group_issues(ISSUES, "storey")  # type: ignore[arg-type]


def test_mypy_strict_accepts_the_module():
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", "task.py"],
        capture_output=True, text=True)
    assert result.returncode == 0, result.stdout


def test_ruff_accepts_the_module():
    result = subprocess.run(
        [sys.executable, "-m", "ruff", "check", "--no-cache", "task.py"],
        capture_output=True, text=True)
    assert result.returncode == 0, result.stdout
