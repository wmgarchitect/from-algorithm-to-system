"""Acceptance tests for the chapter 3.6 task: fixes on a model."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def make_model():
    return {
        "name": "Block B",
        "storeys": {
            "L01": {"elevation": 0.0, "spaces": {}},
            "L02": {
                "elevation": 3.204,
                "spaces": {
                    "2.01": {
                        "name": " flat 2.01 ",
                        "area": 61.27,
                        "doors": [
                            {"tag": "D-1", "rating": " ei30 "},
                            {"tag": "D-2", "rating": "EI60"},
                        ],
                    }
                },
            },
        },
    }


REGISTRY = {
    "round1": lambda x: round(x, 1),
    "clean": lambda s: s.strip().upper(),
    "ei60": lambda s: "EI60",
}
SPACE = ["storeys", "L02", "spaces", "2.01"]


def test_set_at_copies_dicts_and_lists():
    d, items = {"a": 1}, [1, 2, 3]
    assert task.set_at(d, "b", 2) == {"a": 1, "b": 2} and d == {"a": 1}
    assert task.set_at(items, 1, 9) == [1, 9, 3] and items == [1, 2, 3]


def test_update_returns_a_copy():
    d = {"h": 2.847}
    assert task.update(d, "h", REGISTRY["round1"]) == {"h": 2.8}
    assert d == {"h": 2.847}


def test_nested_update_through_dicts_and_lists():
    model = make_model()
    before = copy.deepcopy(model)
    path = SPACE + ["doors", 0, "rating"]
    new = task.nested_update(model, path, REGISTRY["clean"])
    assert new["storeys"]["L02"]["spaces"]["2.01"]["doors"][0] == {
        "tag": "D-1",
        "rating": "EI30",
    }
    assert model == before


def test_empty_path_applies_to_the_whole():
    assert task.nested_update([1, 2], [], len) == 2


def test_untouched_branches_are_shared():
    model = make_model()
    path = SPACE + ["doors", 0, "rating"]
    new = task.nested_update(model, path, REGISTRY["clean"])
    assert new["storeys"]["L01"] is model["storeys"]["L01"]
    doors_new = new["storeys"]["L02"]["spaces"]["2.01"]["doors"]
    doors_old = model["storeys"]["L02"]["spaces"]["2.01"]["doors"]
    assert doors_new[1] is doors_old[1]
    assert doors_new is not doors_old
    assert new["storeys"] is not model["storeys"]


def test_has_path():
    model = make_model()
    assert task.has_path(model, SPACE + ["doors", 1, "tag"])
    assert task.has_path(model, [])
    assert not task.has_path(model, SPACE + ["doors", 2])
    assert not task.has_path(model, SPACE + ["doors", -1])
    assert not task.has_path(model, SPACE + ["doors", "0"])
    assert not task.has_path(model, ["name", "x"])


def test_apply_fixes_values_and_log():
    model = make_model()
    fixes = [
        (["storeys", "L02", "elevation"], "round1"),
        (SPACE + ["name"], "clean"),
        (SPACE + ["doors", 0, "rating"], "clean"),
    ]
    new, log = task.apply_fixes(model, fixes, REGISTRY)
    space = new["storeys"]["L02"]["spaces"]["2.01"]
    assert new["storeys"]["L02"]["elevation"] == 3.2
    assert space["name"] == "FLAT 2.01"
    assert space["doors"][0]["rating"] == "EI30"
    assert log[0] == {
        "path": ("storeys", "L02", "elevation"),
        "fix": "round1",
        "old": 3.204,
        "new": 3.2,
        "status": "ok",
    }
    assert [e["status"] for e in log] == ["ok", "ok", "ok"]


def test_missing_paths_and_unknown_fixes_change_nothing():
    model = make_model()
    fixes = [
        (["storeys", "L03", "elevation"], "round1"),
        (SPACE + ["area"], "square"),
    ]
    new, log = task.apply_fixes(model, fixes, REGISTRY)
    assert new is model
    assert [e["status"] for e in log] == ["missing", "unknown fix"]
    assert all(e["old"] is None and e["new"] is None for e in log)


def test_each_fix_sees_the_fixes_before_it():
    fixes = [(SPACE + ["name"], "clean"), (SPACE + ["name"], "ei60")]
    new, log = task.apply_fixes(make_model(), fixes, REGISTRY)
    assert log[1]["old"] == "FLAT 2.01"
    assert new["storeys"]["L02"]["spaces"]["2.01"]["name"] == "EI60"


def test_the_original_model_never_changes():
    model = make_model()
    before = copy.deepcopy(model)
    fixes = [
        (SPACE + ["area"], "round1"),
        (SPACE + ["doors", 1, "rating"], "clean"),
        (["storeys", "L02", "elevation"], "round1"),
    ]
    task.apply_fixes(model, fixes, REGISTRY)
    assert model == before


def leaf_paths(data, path=()):
    if isinstance(data, dict):
        for k, v in data.items():
            yield from leaf_paths(v, path + (k,))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            yield from leaf_paths(v, path + (i,))
    else:
        yield path


def test_random_updates_match_a_deep_copy_oracle():
    rng = random.Random(36)
    model = make_model()
    model["storeys"]["L01"]["spaces"] = {
        f"1.0{k}": {"area": k * 10.0, "tags": [k, k + 1]}
        for k in range(5)
    }
    before = copy.deepcopy(model)
    oracle = copy.deepcopy(model)
    current = model
    numeric = [
        p
        for p in leaf_paths(model)
        if not isinstance(task_get(model, p), str)
    ]
    for _ in range(200):
        path = list(rng.choice(numeric))
        current = task.nested_update(current, path, lambda v: v + 1)
        parent = task_get(oracle, path[:-1])
        parent[path[-1]] += 1
    assert current == oracle
    assert model == before


def task_get(data, path):
    for key in path:
        data = data[key]
    return data


def test_long_paths_work():
    deep = value = {}
    for _ in range(50):
        value["next"] = {}
        value = value["next"]
    value["x"] = 1
    path = ["next"] * 50 + ["x"]
    new = task.nested_update(deep, path, lambda v: v + 1)
    assert task_get(new, path) == 2 and task_get(deep, path) == 1
