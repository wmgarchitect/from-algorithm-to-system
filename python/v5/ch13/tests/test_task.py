"""Acceptance tests for the chapter 5.13 task: a register of
topics kept in step with weekly findings."""

import copy
import os
import uuid
from importlib import import_module

import pytest

task = import_module(os.environ.get("TASK_MODULE", "task"))
W1, W2, W3 = "2026-12-07", "2026-12-14", "2026-12-21"
DOOR = ("F1/door-6", "Fire door D-06 does not close", ["g6"])
PROXY = ("M1/proxies", "2 elements are proxies", ["g12", "g13"])
WINDOW = ("C1/window-5", "Window W-G5 has no code", ["g5"])
ALL = [DOOR, PROXY, WINDOW]


@pytest.fixture
def week1():
    topics, _ = task.sync({}, ALL, W1)
    return topics


def of(topics, finding):
    return topics[task.topic_guid(finding[0])]


def test_a_guid_from_a_key():
    one = task.topic_guid("M1/proxies")
    assert one == task.topic_guid("M1/proxies")
    assert one != task.topic_guid("M1/proxy")
    assert str(uuid.UUID(one)) == one


def test_the_first_run_opens_everything(week1):
    assert len(week1) == 3
    for topic in week1.values():
        assert topic["status"] == "Open" and topic["comments"] == []
        assert topic["created"] == W1 and topic["modified"] == W1
    assert sorted(t["title"] for t in week1.values()) == sorted(
        f[1] for f in ALL
    )


def test_topics_are_stored_under_the_guid_of_their_key(week1):
    for finding in ALL:
        assert of(week1, finding)["guid"] == task.topic_guid(finding[0])
        assert of(week1, finding)["elements"] == finding[2]


def test_the_same_findings_next_week_change_nothing(week1):
    week2, log = task.sync(week1, ALL, W2)
    assert week2 == week1
    assert [action for _, action in log] == ["kept"] * 3


def test_three_runs_do_not_multiply_the_topics(week1):
    week2, _ = task.sync(week1, ALL, W2)
    week3, _ = task.sync(week2, ALL, W3)
    assert len(week3) == 3 and task.counts(week3) == {"Open": 3}


def test_a_finding_that_is_gone_is_closed(week1):
    week2, _ = task.sync(week1, [PROXY, WINDOW], W2)
    door = of(week2, DOOR)
    assert door["status"] == "Closed" and door["modified"] == W2
    assert door["comments"] == [(W2, "check", "No longer found.")]
    assert door["created"] == W1 and len(week2) == 3


def test_a_closed_topic_that_stays_gone_is_left_alone(week1):
    week2, _ = task.sync(week1, [PROXY, WINDOW], W2)
    week3, log = task.sync(week2, [PROXY, WINDOW], W3)
    assert of(week3, DOOR) == of(week2, DOOR)
    assert task.topic_guid(DOOR[0]) not in [guid for guid, _ in log]


def test_a_closed_topic_found_again_is_reopened(week1):
    week2, _ = task.sync(week1, [PROXY, WINDOW], W2)
    week3, _ = task.sync(week2, ALL, W3)
    door = of(week3, DOOR)
    assert door["status"] == "ReOpened" and door["modified"] == W3
    assert door["comments"][-1] == (W3, "check", "Found again.")
    assert len(door["comments"]) == 2 and door["created"] == W1


def test_title_and_elements_follow_the_finding(week1):
    more = (
        "M1/proxies",
        "3 elements are proxies",
        ["g12", "g13", "g14"],
    )
    week2, _ = task.sync(week1, [DOOR, more, WINDOW], W2)
    proxy = of(week2, PROXY)
    assert proxy["title"] == "3 elements are proxies"
    assert proxy["elements"] == ["g12", "g13", "g14"]
    assert proxy["status"] == "Open" and proxy["created"] == W1


def test_what_people_added_is_kept(week1):
    of(week1, PROXY)["assigned"] = "structure@example.org"
    of(week1, PROXY)["comments"].append((W1, "eng", "Will replace."))
    week2, _ = task.sync(week1, ALL, W2)
    proxy = of(week2, PROXY)
    assert proxy["assigned"] == "structure@example.org"
    assert proxy["comments"] == [(W1, "eng", "Will replace.")]


def test_the_register_passed_in_is_not_changed(week1):
    before = copy.deepcopy(week1)
    task.sync(week1, [PROXY], W2)
    assert week1 == before


def test_the_log_and_the_counts(week1):
    new = ("C1/window-6", "Window W-G6 has no code", ["g6w"])
    week2, log = task.sync(week1, [PROXY, WINDOW, new], W2)
    assert sorted(action for _, action in log) == [
        "closed",
        "kept",
        "kept",
        "opened",
    ]
    assert log == sorted(log)
    assert task.counts(week2) == {"Open": 3, "Closed": 1}
    assert task.sync({}, [], W1) == ({}, []) and task.counts({}) == {}
