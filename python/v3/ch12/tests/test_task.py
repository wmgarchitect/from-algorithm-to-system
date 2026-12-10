"""Acceptance tests for the chapter 3.12 task: a rule registry."""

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

ELEMENTS = [
    {"id": "W-1", "kind": "wall", "fire": None, "thick": 90},
    {"id": "W-2", "kind": "wall", "fire": "EI60", "thick": 200},
    {"id": "D-1", "kind": "door", "width": 800},
]


def office():
    reg = task.Registry()

    @reg.rule("FIRE-01", applies_to="wall")
    def rated(el):
        return None if el["fire"] else "no fire rating"

    @reg.rule("WALL-02", applies_to="wall", severity="warning")
    def thick(el):
        return "thin" if el["thick"] < 100 else None

    @reg.rule("DOOR-01", applies_to="door", after=("FIRE-01",))
    def wide(el):
        return "narrow" if el["width"] < 850 else None

    return reg


def test_the_decorator_returns_the_function():
    reg = task.Registry()

    def check(el):
        return None

    assert reg.rule("A", applies_to="wall")(check) is check
    assert reg.ids() == ["A"]


def test_duplicates_and_bad_severities_are_refused():
    reg = office()
    with pytest.raises(ValueError):
        reg.rule("FIRE-01", applies_to="wall")(lambda el: None)
    with pytest.raises(ValueError):
        reg.rule("X", applies_to="wall", severity="fatal")(
            lambda el: None
        )


def test_registries_never_share_rules():
    a, b = office(), office()
    b.rule("EXTRA", applies_to="wall")(lambda el: None)
    assert a.ids() == ["DOOR-01", "FIRE-01", "WALL-02"]
    assert task.Registry().ids() == []


def test_order_respects_after_then_ids():
    assert office().order() == ["FIRE-01", "DOOR-01", "WALL-02"]
    reg = task.Registry()
    for rid, after in [
        ("Z", ()),
        ("A", ("Z",)),
        ("B", ()),
        ("C", ("A", "B")),
    ]:
        reg.rule(rid, applies_to="x", after=after)(lambda el: None)
    assert reg.order() == ["B", "Z", "A", "C"]


def test_order_refuses_unknown_rules_and_cycles():
    reg = task.Registry()
    reg.rule("A", applies_to="x", after=("B",))(lambda el: None)
    with pytest.raises(ValueError):
        reg.order()
    reg.rule("B", applies_to="x", after=("A",))(lambda el: None)
    with pytest.raises(ValueError):
        reg.order()


def test_run():
    assert office().run(ELEMENTS) == [
        ("FIRE-01", "W-1", "error", "no fire rating"),
        ("DOOR-01", "D-1", "error", "narrow"),
        ("WALL-02", "W-1", "warning", "thin"),
    ]


def test_select_sees_metadata_only():
    seen = []

    def errors_only(meta):
        seen.append(sorted(meta))
        return meta["severity"] == "error"

    results = office().run(ELEMENTS, select=errors_only)
    assert [r[0] for r in results] == ["FIRE-01", "DOOR-01"]
    assert seen[0] == ["after", "applies_to", "id", "severity"]


def test_a_crashing_rule_does_not_stop_the_run():
    reg = office()

    @reg.rule("DOOR-02", applies_to="door")
    def leaf(el):
        return "too many leaves" if el["leaves"] > 2 else None

    results = reg.run(ELEMENTS)
    assert ("DOOR-02", "D-1", "crash", "KeyError: 'leaves'") in results
    assert len(results) == 4


def test_summary():
    assert task.summary(office().run(ELEMENTS)) == {
        "error": 2,
        "warning": 1,
    }
    assert task.summary([]) == {}


def test_run_does_not_change_elements():
    before = copy.deepcopy(ELEMENTS)
    office().run(ELEMENTS)
    assert ELEMENTS == before


def test_random_dependency_graphs():
    rng = random.Random(312)
    for _ in range(40):
        reg = task.Registry()
        ids = [f"R{i:02}" for i in range(rng.randint(1, 15))]
        for i, rid in enumerate(ids):
            after = tuple(
                rng.sample(ids[:i], min(i, rng.randint(0, 3)))
            )
            reg.rule(rid, applies_to="x", after=after)(lambda el: None)
        order = reg.order()
        assert sorted(order) == ids
        pos = {rid: k for k, rid in enumerate(order)}
        for rid in ids:
            meta_after = [d for d in ids if pos[d] < pos[rid]]
            assert set(reg_after(reg, rid)) <= set(meta_after)


def reg_after(reg, rid):
    found = []
    reg.run([], select=lambda m: found.append(m) or False)
    return next(m["after"] for m in found if m["id"] == rid)


def test_two_tools_in_one_process():
    first = task.Registry()
    first.rule("FIRE-01", applies_to="wall")(lambda el: "a")
    second = task.Registry()
    second.rule("FIRE-01", applies_to="wall")(lambda el: "b")
    wall = [{"id": "W", "kind": "wall"}]
    assert first.run(wall)[0][3] == "a"
    assert second.run(wall)[0][3] == "b"
