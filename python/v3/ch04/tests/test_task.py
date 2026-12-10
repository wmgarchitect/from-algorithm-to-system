"""Acceptance tests for the chapter 3.4 task: a rule table."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

DOOR = {"id": "D-1", "kind": "door", "width": 800, "rating": "EI30"}


def test_at_least():
    assert task.at_least("width", 850)(DOOR) == "width 800 < 850"
    assert task.at_least("width", 800)(DOOR) is None


def test_at_most():
    assert task.at_most("width", 700)(DOOR) == "width 800 > 700"
    assert task.at_most("width", 800)(DOOR) is None


def test_missing_field_is_a_problem_not_an_error():
    assert task.at_least("rise", 1)(DOOR) == "rise missing"
    assert task.at_most("rise", 1)(DOOR) == "rise missing"
    assert task.one_of("leaf", ("single",))(DOOR) == "leaf missing"


def test_one_of():
    rule = task.one_of("rating", ("EI60", "EI90"))
    assert rule(DOOR) == "rating 'EI30' not allowed"
    assert task.one_of("rating", ("EI30",))(DOOR) is None


def test_when():
    external = task.when(
        lambda el: el.get("external", False),
        task.at_least("width", 900),
    )
    assert external(DOOR) is None
    assert external({**DOOR, "external": True}) == "width 800 < 900"


def test_rules_from_spec_keeps_each_rule_its_own_values():
    rules = task.rules_from_spec(
        [
            ("min", "width", 850),
            ("max", "width", 700),
            ("min", "height", 2100),
        ]
    )
    assert [r(DOOR) for r in rules] == [
        "width 800 < 850",
        "width 800 > 700",
        "height missing",
    ]


def test_rules_from_spec_one_of_and_errors():
    rules = task.rules_from_spec([("one_of", "rating", ("EI60",))])
    assert rules[0](DOOR) == "rating 'EI30' not allowed"
    with pytest.raises(ValueError):
        task.rules_from_spec([("between", "width", (1, 2))])
    assert task.rules_from_spec([]) == []


def test_check_orders_results():
    table = {
        "door": [
            task.at_least("width", 850),
            task.one_of("rating", ("EI60",)),
        ],
        "ramp": [task.at_most("rise", 500)],
    }
    elements = [
        DOOR,
        {"id": "R-1", "kind": "ramp", "rise": 600},
        {"id": "D-2", "kind": "door", "width": 900, "rating": "EI60"},
    ]
    assert task.check(elements, table) == [
        ("D-1", "width 800 < 850"),
        ("D-1", "rating 'EI30' not allowed"),
        ("R-1", "rise 600 > 500"),
    ]


def test_check_skips_unknown_kinds_and_changes_nothing():
    calls = []

    def spy(el):
        calls.append(el["id"])
        return None

    elements = [DOOR, {"id": "S-1", "kind": "stair"}]
    before = copy.deepcopy(elements)
    assert task.check(elements, {"door": [spy]}) == []
    assert calls == ["D-1"]
    assert elements == before


def test_a_rule_is_a_value_that_can_be_shared():
    wide = task.at_least("width", 1000)
    table = {"door": [wide], "corridor": [wide]}
    elements = [DOOR, {"id": "C-1", "kind": "corridor", "width": 900}]
    first = task.check(elements, table)
    assert first == task.check(elements, table)
    assert [p for _, p in first] == [
        "width 800 < 1000",
        "width 900 < 1000",
    ]


def test_spec_rules_match_direct_rules():
    rng = random.Random(4)
    make = {"min": task.at_least, "max": task.at_most}
    spec = [
        (
            rng.choice(["min", "max"]),
            rng.choice(["a", "b", "c"]),
            rng.randint(0, 20),
        )
        for _ in range(60)
    ]
    built = task.rules_from_spec(spec)
    for _ in range(30):
        el = {
            k: rng.randint(0, 20) for k in "abc" if rng.random() < 0.8
        }
        assert [r(el) for r in built] == [
            make[op](f, n)(el) for op, f, n in spec
        ]


def test_when_and_spec_compose():
    rules = [
        task.when(lambda el: el["kind"] == "door", r)
        for r in task.rules_from_spec([("min", "width", 850)])
    ]
    table = {"door": rules, "wc": rules}
    wc = {"id": "WC-1", "kind": "wc", "width": 10}
    assert task.check([DOOR, wc], table) == [("D-1", "width 800 < 850")]
