"""Acceptance tests for the chapter 3.14 task: commands with undo."""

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

MODEL = {
    "1.01": {"name": "Living", "x": 0.0, "y": 0.0},
    "1.02": {"name": "Kitchen", "x": 6.0, "y": 0.0},
}


def test_apply_each_op():
    m = task.apply(
        MODEL, {"op": "rename", "id": "1.02", "name": "Cook"}
    )
    assert (
        m["1.02"]["name"] == "Cook"
        and MODEL["1.02"]["name"] == "Kitchen"
    )
    m = task.apply(
        MODEL, {"op": "move", "id": "1.01", "dx": 1.5, "dy": -2}
    )
    assert (m["1.01"]["x"], m["1.01"]["y"]) == (1.5, -2.0)
    m = task.apply(MODEL, {"op": "delete", "id": "1.01"})
    assert list(m) == ["1.02"]
    room = {"name": "Store", "x": 9.0, "y": 0.0}
    m = task.apply(MODEL, {"op": "add", "id": "1.03", "room": room})
    assert m["1.03"] == room


def test_apply_refuses_bad_commands():
    for cmd in [
        {"op": "paint", "id": "1.01"},
        {"op": "delete", "id": "9.99"},
        {
            "op": "add",
            "id": "1.01",
            "room": {"name": "x", "x": 0, "y": 0},
        },
    ]:
        with pytest.raises(ValueError):
            task.apply(MODEL, cmd)


def test_inverse_undoes_each_op():
    cmds = [
        {"op": "rename", "id": "1.02", "name": "Cook"},
        {"op": "move", "id": "1.01", "dx": 1.5, "dy": -2.0},
        {"op": "delete", "id": "1.01"},
        {
            "op": "add",
            "id": "1.03",
            "room": {"name": "S", "x": 1, "y": 2},
        },
    ]
    for cmd in cmds:
        after = task.apply(MODEL, cmd)
        assert task.apply(after, task.inverse(MODEL, cmd)) == MODEL


def test_undo_and_redo():
    h = task.History(MODEL)
    h.do({"op": "rename", "id": "1.01", "name": "Lounge"})
    h.do({"op": "move", "id": "1.01", "dx": 2.0, "dy": 0.0})
    assert h.undo() and h.model["1.01"]["x"] == 0.0
    assert h.undo() and h.model == MODEL
    assert not h.undo()
    assert h.redo() and h.model["1.01"]["name"] == "Lounge"
    assert h.redo() and h.model["1.01"]["x"] == 2.0
    assert not h.redo()


def test_a_new_command_empties_redo():
    h = task.History(MODEL)
    h.do({"op": "rename", "id": "1.01", "name": "A"})
    h.undo()
    h.do({"op": "rename", "id": "1.02", "name": "B"})
    assert not h.redo()
    assert h.model["1.01"]["name"] == "Living"
    assert [c["name"] for c in h.log()] == ["B"]


def test_a_refused_command_changes_nothing():
    h = task.History(MODEL)
    h.do({"op": "rename", "id": "1.01", "name": "A"})
    h.undo()
    with pytest.raises(ValueError):
        h.do({"op": "delete", "id": "nope"})
    assert h.model == MODEL and h.redo()


def test_undoing_a_delete_restores_the_whole_room():
    h = task.History(MODEL)
    h.do({"op": "move", "id": "1.02", "dx": 1.0, "dy": 1.0})
    h.do({"op": "delete", "id": "1.02"})
    h.undo()
    assert h.model["1.02"] == {"name": "Kitchen", "x": 7.0, "y": 1.0}


def test_log():
    h = task.History(MODEL)
    cmd = {"op": "rename", "id": "1.01", "name": "A"}
    h.do(cmd)
    cmd["name"] = "changed after"
    assert h.log() == [{"op": "rename", "id": "1.01", "name": "A"}]


def test_nothing_is_changed_in_place():
    before = copy.deepcopy(MODEL)
    h = task.History(MODEL)
    h.do({"op": "move", "id": "1.01", "dx": 1.0, "dy": 0.0})
    h.do({"op": "delete", "id": "1.02"})
    h.undo()
    assert MODEL == before


def random_command(rng, model, k):
    ids = sorted(model)
    op = rng.choice(
        ["add", "delete", "rename", "move"] if ids else ["add"]
    )
    if op == "add":
        room = {"name": f"R{k}", "x": float(k), "y": 0.0}
        return {"op": "add", "id": f"n{k}", "room": room}
    rid = rng.choice(ids)
    if op == "delete":
        return {"op": "delete", "id": rid}
    if op == "rename":
        return {"op": "rename", "id": rid, "name": f"N{k}"}
    return {"op": "move", "id": rid, "dx": rng.randint(-3, 3), "dy": 1}


def test_random_sessions_undo_to_the_start():
    rng = random.Random(314)
    for _ in range(30):
        h = task.History(MODEL)
        states = [h.model]
        for k in range(rng.randint(1, 25)):
            h.do(random_command(rng, h.model, k))
            states.append(h.model)
        while h.undo():
            states.pop()
            assert h.model == states[-1]
        assert h.model == MODEL


def test_random_undo_redo_matches_replay():
    rng = random.Random(3141)
    for _ in range(30):
        h = task.History(MODEL)
        for k in range(40):
            r = rng.random()
            if r < 0.5:
                h.do(random_command(rng, h.model, k))
            elif r < 0.75:
                h.undo()
            else:
                h.redo()
            replay = MODEL
            for cmd in h.log():
                replay = task.apply(replay, cmd)
            assert replay == h.model


def test_histories_are_independent():
    a, b = task.History(MODEL), task.History(MODEL)
    a.do({"op": "delete", "id": "1.01"})
    assert b.model == MODEL and not b.undo()
