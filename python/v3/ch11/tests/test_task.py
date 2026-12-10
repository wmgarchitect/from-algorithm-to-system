"""Acceptance tests for the chapter 3.11 task: a schema checker."""

import copy
import json
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

RULE = {
    "type": "dict",
    "keys": {
        "applies_to": {"type": "str"},
        "kind": {"type": "str", "enum": ["min", "max"]},
        "field": {"type": "str"},
        "value": {"type": "number", "min": 0},
        "severity": {
            "type": "str",
            "enum": ["error", "warning"],
            "default": "error",
        },
    },
    "required": ["applies_to", "field", "kind", "value"],
}
STANDARD = {
    "type": "dict",
    "keys": {
        "name": {"type": "str"},
        "version": {"type": "int", "min": 1, "max": 3, "default": 3},
        "strict": {"type": "bool", "default": False},
        "rules": {"type": "list", "items": RULE},
    },
    "required": ["name", "rules"],
}
GOOD = {
    "name": "Office",
    "rules": [
        {
            "applies_to": "door",
            "kind": "min",
            "field": "width",
            "value": 850,
        },
    ],
}


def test_valid_data_has_no_problems():
    assert task.validate(GOOD, STANDARD) == []


def test_types_at_the_top():
    assert task.validate([], STANDARD) == [
        "config: expected dict, got list"
    ]
    assert task.validate("x", {"type": "int"}) == [
        "config: expected int, got str"
    ]


def test_missing_and_unknown_keys():
    data = {"rules": [], "colour": "red", "author": "W"}
    assert task.validate(data, STANDARD) == [
        "config: missing required key 'name'",
        "config: unknown key 'author'",
        "config: unknown key 'colour'",
    ]


def test_paths_into_lists_and_dicts():
    data = copy.deepcopy(GOOD)
    data["rules"].append(
        {
            "applies_to": "ramp",
            "kind": "maximum",
            "field": "gradient",
            "value": -1,
        }
    )
    assert task.validate(data, STANDARD) == [
        "config.rules[1].kind: 'maximum' not one of ['min', 'max']",
        "config.rules[1].value: -1 below minimum 0",
    ]


def test_booleans_are_not_numbers():
    data = copy.deepcopy(GOOD)
    data["rules"][0]["value"] = True
    data["version"] = False
    assert task.validate(data, STANDARD) == [
        "config.rules[0].value: expected number, got bool",
        "config.version: expected int, got bool",
    ]


def test_ints_are_numbers_but_floats_are_not_ints():
    assert task.validate(3, {"type": "number"}) == []
    assert task.validate(3.0, {"type": "int"}) == [
        "config: expected int, got float"
    ]
    assert task.validate(4, {"type": "int", "max": 3}) == [
        "config: 4 above maximum 3"
    ]


def test_wrong_type_gets_only_the_type_message():
    assert task.validate("850", {"type": "number", "min": 900}) == [
        "config: expected number, got str"
    ]


def test_with_defaults_fills_at_every_depth_and_copies():
    before = copy.deepcopy(GOOD)
    out = task.with_defaults(GOOD, STANDARD)
    assert out["version"] == 3 and out["strict"] is False
    assert out["rules"][0]["severity"] == "error"
    assert GOOD == before


def test_defaults_do_not_override_values():
    data = {**GOOD, "version": 1}
    assert task.with_defaults(data, STANDARD)["version"] == 1


def test_load():
    out = task.load(json.dumps(GOOD), STANDARD)
    assert out["rules"][0]["severity"] == "error"
    with pytest.raises(ValueError) as info:
        task.load('{"rules": [{"kind": "min"}]}', STANDARD)
    lines = str(info.value).splitlines()
    assert lines[0] == "config: missing required key 'name'"
    assert len(lines) == 4
    with pytest.raises(ValueError):
        task.load("{not json", STANDARD)


def test_random_breakage_is_always_reported():
    rng = random.Random(311)
    bad_values = [True, "850", None, [850], -5]
    for _ in range(60):
        data = copy.deepcopy(GOOD)
        data["rules"] = [
            copy.deepcopy(GOOD["rules"][0]) for _ in range(5)
        ]
        i = rng.randrange(5)
        data["rules"][i]["value"] = rng.choice(bad_values)
        errors = task.validate(data, STANDARD)
        assert len(errors) == 1
        assert errors[0].startswith(f"config.rules[{i}].value: ")


def test_validate_does_not_change_its_input():
    data = {"rules": [{"value": "x"}]}
    before = copy.deepcopy(data)
    task.validate(data, STANDARD)
    assert data == before
