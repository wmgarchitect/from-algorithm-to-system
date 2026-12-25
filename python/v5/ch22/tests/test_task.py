"""Acceptance tests for the chapter 5.22 task: the numbers of a
report."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import deliveries  # noqa: E402
from rules import RULES, Result, run  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def weeks():
    one, two = deliveries.week1(), deliveries.week2()
    present = {e.GlobalId for e in two.by_type("IfcRoot")}
    return run(one), run(two), present


def rows(text):
    """'A x pass, B x fail' -> results, with the guid as the name."""
    return [
        Result(rule, guid, guid, status)
        for rule, guid, status in (
            part.split() for part in text.split(",")
        )
    ]


def test_tally_of_the_clinic(weeks):
    counts = task.tally(weeks[0], RULES)
    assert counts["R1"] == (2, 1, 0)
    assert counts["R3"] == (45, 5, 0)
    assert counts["R5"] == (0, 0, 12)
    assert sum(map(sum, counts.values())) == 92


def test_tally_keeps_every_rule_in_order(weeks):
    counts = task.tally(weeks[0], RULES)
    assert list(counts) == ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
    assert counts["R7"] == (0, 0, 0)
    assert task.tally([], ["B", "A"]) == {
        "B": (0, 0, 0),
        "A": (0, 0, 0),
    }


def test_proven(weeks):
    rate = task.proven(weeks[0], RULES)
    assert rate["R1"] == pytest.approx(2 / 3)
    assert rate["R2"] == pytest.approx(13 / 14)
    assert rate["R6"] == 1.0


def test_proven_unknown_and_nothing(weeks):
    rate = task.proven(weeks[0], RULES)
    assert rate["R5"] == 0.0
    assert rate["R7"] is None
    assert task.proven(rows("A x unknown, A y pass"), ["A"]) == {
        "A": 0.5
    }


def test_clean_share_of_the_clinic(weeks):
    assert task.clean_share(weeks[0]) == pytest.approx(43 / 61)
    assert task.clean_share(weeks[1]) == pytest.approx(49 / 60)


def test_clean_share_counts_things_not_checks():
    results = rows("A x pass, B x pass, C x fail, A y pass")
    assert task.clean_share(results) == 0.5
    assert task.clean_share(rows("A x fail, B x fail, C x fail")) == 0.0
    assert task.clean_share([]) is None


def test_clean_share_unknown_is_not_clean():
    results = rows("A x pass, B x unknown, A y pass, A z pass")
    assert task.clean_share(results) == pytest.approx(2 / 3)
    assert task.clean_share(rows("A x unknown")) == 0.0


def test_movement_of_the_clinic(weeks):
    before, after, present = weeks
    moved = task.movement(before, after, present)
    name = {r.guid: r.name for r in before + after}
    named = {
        kind: sorted((rule, name[g]) for rule, g in found)
        for kind, found in moved.items()
    }
    assert named == {
        "fixed": [("R1", "D-06"), ("R3", "W-G5"), ("R4", "Landing")],
        "new": [("R2", "D-09"), ("R5", "W-13")],
        "open": [
            ("R2", "D-12"),
            ("R3", "Object 12"),
            ("R3", "PW-15"),
            ("R3", "W-G6"),
        ],
        "removed": [("R3", "Object 13")],
    }


def test_movement_small_cases():
    before = rows("A x fail, A y fail, A z fail, B x pass")
    after = rows("A x fail, A y pass, B x fail")
    assert task.movement(before, after, {"x", "y"}) == {
        "fixed": [("A", "y")],
        "new": [("B", "x")],
        "open": [("A", "x")],
        "removed": [("A", "z")],
    }
    empty = {"fixed": [], "new": [], "open": [], "removed": []}
    assert task.movement([], [], set()) == empty


def test_movement_unknown_and_unjudged():
    before = rows("A x fail, A y fail, A w unknown")
    after = rows("A x unknown, A w fail")
    moved = task.movement(before, after, {"x", "y", "w"})
    assert moved["fixed"] == [("A", "x"), ("A", "y")]
    assert moved["new"] == [("A", "w")]
    assert moved["open"] == [] and moved["removed"] == []


def test_shares_add_up():
    assert task.shares([72, 8, 12]) == [78, 9, 13]
    assert task.shares([1, 1, 1]) == [34, 33, 33]
    assert task.shares([2, 1], 10) == [7, 3]
    assert task.shares([45, 5, 0], 300) == [270, 30, 0]
    for counts in ([1, 2, 3, 5, 7], [13, 1, 0], [1] * 7):
        assert sum(task.shares(counts)) == 100


def test_shares_edges():
    assert task.shares([0, 0, 0]) == [0, 0, 0]
    assert task.shares([]) == []
    assert task.shares([5]) == [100]
    assert task.shares([1, 1], 3) == [2, 1]
    assert task.shares([1, 999]) == [0, 100]
