"""Acceptance tests for the chapter 3.3 task: an immutable register."""

import copy
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def register():
    return {
        "A-101": {
            "title": "Ground floor plan",
            "revs": [{"rev": "P1", "date": "2026-11-02"}],
        },
        "A-102": {"title": "First floor plan", "revs": []},
    }


def test_add_sheet_returns_a_new_register():
    old = register()
    new = task.add_sheet(old, "A-201", "Sections")
    assert new["A-201"] == {"title": "Sections", "revs": []}
    assert old == register() and "A-201" not in old


def test_add_existing_sheet_is_an_error():
    with pytest.raises(ValueError):
        task.add_sheet(register(), "A-101", "Again")


def test_issue_revision_leaves_the_old_register_alone():
    old = register()
    new = task.issue_revision(old, "A-101", "P2", "2026-12-01")
    assert [r["rev"] for r in new["A-101"]["revs"]] == ["P1", "P2"]
    assert old == register()


def test_issue_revision_shares_untouched_sheets():
    old = register()
    new = task.issue_revision(old, "A-101", "P2", "2026-12-01")
    assert new["A-102"] is old["A-102"]
    assert new is not old


def test_issue_revision_copies_the_path_it_changes():
    old = register()
    new = task.issue_revision(old, "A-101", "P2", "2026-12-01")
    assert new["A-101"] is not old["A-101"]
    assert new["A-101"]["revs"] is not old["A-101"]["revs"]
    assert new["A-101"]["revs"][0] is old["A-101"]["revs"][0]


def test_issue_revision_errors():
    with pytest.raises(KeyError):
        task.issue_revision(register(), "Z-1", "P1", "2026-12-01")
    with pytest.raises(ValueError):
        task.issue_revision(register(), "A-101", "P1", "2026-12-01")


def test_retitle_and_withdraw():
    old = register()
    new = task.retitle(old, "A-101", "Ground floor GA")
    assert new["A-101"]["title"] == "Ground floor GA"
    assert new["A-101"]["revs"] is old["A-101"]["revs"]
    gone = task.withdraw(new, "A-102")
    assert sorted(gone) == ["A-101"] and "A-102" in new
    assert old == register()
    with pytest.raises(KeyError):
        task.retitle(old, "Z-1", "x")
    with pytest.raises(KeyError):
        task.withdraw(old, "Z-1")


def test_current_revision():
    reg = register()
    assert task.current_revision(reg, "A-101") == "P1"
    assert task.current_revision(reg, "A-102") is None
    reg = task.issue_revision(reg, "A-102", "P1", "2026-12-02")
    reg = task.issue_revision(reg, "A-102", "C1", "2026-12-09")
    assert task.current_revision(reg, "A-102") == "C1"


def test_changed_sheets():
    old = register()
    new = task.add_sheet(old, "A-201", "Sections")
    new = task.issue_revision(new, "A-101", "P2", "2026-12-01")
    new = task.withdraw(new, "A-102")
    assert task.changed_sheets(old, new) == ["A-101", "A-102", "A-201"]
    assert task.changed_sheets(old, register()) == []


def test_every_earlier_register_survives_later_changes():
    rng = random.Random(3)
    reg = register()
    history = [(reg, copy.deepcopy(reg))]
    for step in range(200):
        sheets = sorted(reg)
        op = rng.choice(["add", "issue", "retitle", "withdraw"])
        if op == "add" or not sheets:
            reg = task.add_sheet(reg, f"S-{step}", f"Sheet {step}")
        elif op == "issue":
            reg = task.issue_revision(
                reg, rng.choice(sheets), f"R{step}", "2026-12-10"
            )
        elif op == "retitle":
            reg = task.retitle(reg, rng.choice(sheets), f"T{step}")
        elif len(sheets) > 1:
            reg = task.withdraw(reg, rng.choice(sheets))
        history.append((reg, copy.deepcopy(reg)))
    for value, snapshot in history:
        assert value == snapshot


def test_a_large_register_is_not_deep_copied():
    reg = {
        f"S-{i}": {
            "title": f"Sheet {i}",
            "revs": [{"rev": "P1", "date": "2026-11-02"}],
        }
        for i in range(5000)
    }
    start = time.perf_counter()
    for i in range(300):
        reg = task.issue_revision(reg, f"S-{i}", "P2", "2026-12-10")
    assert time.perf_counter() - start < 1.0


def test_works_on_tuples_of_revisions_too():
    old = {
        "A-1": {"title": "Plan", "revs": ({"rev": "P1", "date": "x"},)}
    }
    new = task.issue_revision(old, "A-1", "P2", "y")
    assert [r["rev"] for r in new["A-1"]["revs"]] == ["P1", "P2"]
    assert len(old["A-1"]["revs"]) == 1
