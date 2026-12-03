"""Acceptance tests for the chapter 2.8 task: nesting and counts."""

import ast
import copy
import inspect
import os
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
check_nesting = task.check_nesting
count_kinds = task.count_kinds

RULES = {
    "Building": {"Storey"},
    "Storey": {"Space"},
    "Space": {"Wall", "Door", "Window"},
}


def node(kind, name, *children):
    return {"kind": kind, "name": name, "children": list(children)}


def building():
    return node(
        "Building",
        "Block A",
        node(
            "Storey",
            "L01",
            node(
                "Space",
                "Flat 1A",
                node("Wall", "W-101"),
                node("Door", "D-101"),
            ),
            node(
                "Space",
                "Flat 1B",
                node("Wall", "W-102"),
                node("Window", "N-101"),
            ),
        ),
        node(
            "Storey",
            "Roof",
            node("Space", "Plant room", node("Door", "D-R01")),
        ),
    )


def test_sound_model_has_no_violations():
    assert check_nesting(building(), RULES) == []


def test_count_kinds():
    assert count_kinds(building()) == {
        "Building": 1,
        "Storey": 2,
        "Space": 3,
        "Wall": 2,
        "Door": 2,
        "Window": 1,
    }


def test_door_under_storey():
    model = building()
    model["children"][0]["children"].append(node("Door", "D-99"))
    assert check_nesting(model, RULES) == [
        ("Block A / L01 / D-99", "Door", "Storey")
    ]


def test_checking_continues_below_a_violation():
    model = building()
    flat = model["children"][0]["children"][0]
    flat["children"].append(
        node("Storey", "Mezzanine", node("Door", "D-M1"))
    )
    assert check_nesting(model, RULES) == [
        ("Block A / L01 / Flat 1A / Mezzanine", "Storey", "Space"),
        (
            "Block A / L01 / Flat 1A / Mezzanine / D-M1",
            "Door",
            "Storey",
        ),
    ]


def test_unknown_kind_is_reported_not_crashed():
    model = building()
    model["children"][1]["children"].append(
        node("Stair", "ST-1", node("Wall", "W-S1"))
    )
    assert check_nesting(model, RULES) == [
        ("Block A / Roof / ST-1", "Stair", "Storey"),
        ("Block A / Roof / ST-1 / W-S1", "Wall", "Stair"),
    ]


def test_leaf_node():
    leaf = node("Wall", "W-1")
    assert check_nesting(leaf, RULES) == []
    assert count_kinds(leaf) == {"Wall": 1}


def test_count_twice_gives_the_same_answer():
    model = building()
    first = count_kinds(model)
    second = count_kinds(model)
    assert first == second
    assert first["Door"] == 2


def test_counts_of_a_subtree_stand_alone():
    model = building()
    count_kinds(model)
    roof = model["children"][1]
    assert count_kinds(roof) == {"Storey": 1, "Space": 1, "Door": 1}


def test_check_twice_gives_the_same_answer():
    model = building()
    model["children"][0]["children"].append(node("Door", "D-99"))
    assert check_nesting(model, RULES) == check_nesting(model, RULES)


def test_depth_is_not_fixed():
    chain = node("Space", "S0")
    tip = chain
    for i in range(1, 300):
        child = node("Space", f"S{i}")
        tip["children"].append(child)
        tip = child
    found = check_nesting(chain, RULES)
    assert len(found) == 299
    assert count_kinds(chain) == {"Space": 300}


def test_model_unchanged():
    model = building()
    model["children"][0]["children"].append(node("Door", "D-99"))
    before = copy.deepcopy(model)
    check_nesting(model, RULES)
    count_kinds(model)
    assert model == before


def test_both_functions_are_recursive():
    for fn in (check_nesting, count_kinds):
        tree = ast.parse(inspect.getsource(fn))
        names = {
            n.func.id
            for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
        }
        assert fn.__name__ in names, fn.__name__
