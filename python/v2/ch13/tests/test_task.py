"""Acceptance tests for the chapter 2.13 task: IssueQueue."""

import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
IssueQueue = task.IssueQueue


def drain(q):
    out = []
    while (item := q.pop()) is not None:
        out.append(item[0])
    return out


def test_highest_severity_first():
    q = IssueQueue()
    q.add("a", 1, "wall without type")
    q.add("b", 3, "duplicate GUID")
    q.add("c", 2, "door without rating")
    assert q.pop() == ("b", 3, "duplicate GUID")
    assert drain(q) == ["c", "a"]


def test_equal_severity_in_order_of_adding():
    q = IssueQueue()
    for i in "xyz":
        q.add(i, 2, "same")
    assert drain(q) == ["x", "y", "z"]


def test_raised_severity_comes_first():
    q = IssueQueue()
    q.add("old", 3, "")
    q.add("raised", 1, "")
    q.reprioritize("raised", 4)
    assert drain(q) == ["raised", "old"]


def test_lowered_severity_goes_later():
    q = IssueQueue()
    q.add("lowered", 5, "")
    q.add("other", 3, "")
    q.reprioritize("lowered", 1)
    assert q.pop() == ("other", 3, "")
    assert q.pop() == ("lowered", 1, "")


def test_reprioritized_issue_joins_the_back_of_its_level():
    q = IssueQueue()
    q.add("a", 2, "")
    q.add("b", 1, "")
    q.add("c", 2, "")
    q.reprioritize("b", 2)
    assert drain(q) == ["a", "c", "b"]


def test_resolved_never_pops_and_pending_drops():
    q = IssueQueue()
    for i, s in [("a", 1), ("b", 2), ("c", 3)]:
        q.add(i, s, "")
    assert q.pending() == 3
    q.resolve("c")
    assert q.pending() == 2
    assert drain(q) == ["b", "a"]
    assert q.pending() == 0


def test_pop_on_empty_and_on_all_cancelled():
    q = IssueQueue()
    assert q.pop() is None
    q.add("a", 1, "")
    q.add("b", 2, "")
    q.reprioritize("a", 3)
    q.resolve("a")
    q.resolve("b")
    assert q.pop() is None and q.pending() == 0


def test_missing_ids_raise():
    q = IssueQueue()
    q.add("a", 1, "")
    with pytest.raises(KeyError):
        q.reprioritize("zz", 2)
    with pytest.raises(KeyError):
        q.resolve("zz")
    with pytest.raises(KeyError):
        q.add("a", 2, "again")


def test_resolved_id_can_be_added_again():
    q = IssueQueue()
    q.add("a", 5, "first")
    q.add("b", 3, "")
    q.resolve("a")
    q.add("a", 1, "second")
    assert q.pop() == ("b", 3, "")
    assert q.pop() == ("a", 1, "second")
    assert q.pop() is None


def test_pending_unchanged_by_reprioritize():
    q = IssueQueue()
    q.add("a", 1, "")
    q.add("b", 1, "")
    for s in range(2, 6):
        q.reprioritize("a", s)
    assert q.pending() == 2
    assert drain(q) == ["a", "b"]


def test_matches_a_sorted_model():
    rng = random.Random(4)
    q = IssueQueue()
    key = {}  # id -> (severity, arrival), as the contract defines it
    for i in range(300):
        s = rng.randint(1, 5)
        q.add(f"i{i}", s, "")
        key[f"i{i}"] = (s, i)
    for n, i in enumerate(rng.sample(range(300), 100)):
        s = rng.randint(1, 5)
        q.reprioritize(f"i{i}", s)
        key[f"i{i}"] = (s, 300 + n)  # placed as if added now
    expected = sorted(key, key=lambda k: (-key[k][0], key[k][1]))
    assert drain(q) == expected


def test_fast_enough():
    q = IssueQueue()
    start = time.perf_counter()
    for i in range(10_000):
        q.add(str(i), i % 7, "")
    for i in range(0, 10_000, 2):
        q.reprioritize(str(i), 9)
    assert len(drain(q)) == 10_000
    assert time.perf_counter() - start < 1.0
