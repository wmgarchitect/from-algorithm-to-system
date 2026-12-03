"""Acceptance tests for the chapter 2.6 task: find_missing_guids."""

import ast
import copy
import inspect
import os
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
find_missing_guids = task.find_missing_guids


def node(name, children=(), **extra):
    return {"name": name, "children": list(children), **extra}


def sample():
    return node(
        "Block A",
        [
            node(
                "Level 1",
                [
                    node(
                        "Room 101",
                        [
                            node("Door D-01", guid="g-1"),
                            node("Window W-01", guid=""),
                        ],
                    ),
                    node("Room 102"),
                ],
            ),
            node(
                "Level 2",
                [
                    node("Room 201", [node("Door D-07", guid="")]),
                ],
            ),
        ],
    )


W01 = "Block A / Level 1 / Room 101 / Window W-01"
D07 = "Block A / Level 2 / Room 201 / Door D-07"


def test_paths_found():
    paths, _, _ = find_missing_guids(sample())
    assert sorted(paths) == [W01, D07]


def test_paths_in_depth_first_order():
    paths, _, _ = find_missing_guids(sample())
    assert paths == [W01, D07]


def test_visited_count():
    assert find_missing_guids(sample())[1] == 9


def test_depth():
    assert find_missing_guids(sample())[2] == 4


def test_single_node():
    assert find_missing_guids(node("Site")) == ([], 1, 1)


def test_root_element_without_guid():
    paths, visited, depth = find_missing_guids(node("Kiosk", guid=None))
    assert (paths, visited, depth) == (["Kiosk"], 1, 1)


def test_none_counts_containers_do_not():
    model = node(
        "B",
        [
            node(
                "L1", [node("Wall", guid=None), node("Slab", guid="g")]
            ),
            node("L2"),
        ],
    )
    paths, visited, depth = find_missing_guids(model)
    assert paths == ["B / L1 / Wall"]
    assert (visited, depth) == (5, 3)


def test_element_with_children():
    model = node(
        "B",
        [
            node(
                "Curtain wall",
                [node("Panel 1", guid=""), node("Panel 2", guid="")],
                guid="cw",
            ),
        ],
    )
    paths, _, _ = find_missing_guids(model)
    assert paths == [
        "B / Curtain wall / Panel 1",
        "B / Curtain wall / Panel 2",
    ]


def test_wide_level_keeps_listed_order():
    names = [f"Door {i:04d}" for i in range(1000)]
    model = node("Level", [node(n, guid="") for n in names])
    paths, visited, depth = find_missing_guids(model)
    assert paths == [f"Level / {n}" for n in names]
    assert (visited, depth) == (1001, 2)


def test_deep_chain_needs_no_recursion():
    model = node("n0", guid="")
    tip = model
    for i in range(1, 5000):
        child = node(f"n{i}")
        tip["children"].append(child)
        tip = child
    paths, visited, depth = find_missing_guids(model)
    assert (paths, visited, depth) == (["n0"], 5000, 5000)


def test_model_unchanged():
    model = sample()
    before = copy.deepcopy(model)
    find_missing_guids(model)
    assert model == before


def test_no_recursive_call():
    tree = ast.parse(inspect.getsource(find_missing_guids))
    calls = [
        n.func.id
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
    ]
    assert "find_missing_guids" not in calls
