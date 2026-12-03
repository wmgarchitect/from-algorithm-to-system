"""Acceptance tests for the chapter 3.1 task: a finish take-off."""

import ast
import copy
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
NAME = os.environ.get("TASK_MODULE", "task")
task = import_module(NAME)

LINES = [
    "R-101;oak;14.5;15.4",
    "R-102;tile;6.2;10.1",
    "R-103;;8.0;11.6",
    "R-104;oak;15.2;15.8",
    "R-105;tile;-1;4.0",
]


def room(room_id, finish, area, perimeter):
    return {
        "id": room_id,
        "finish": finish,
        "area": area,
        "perimeter": perimeter,
    }


ROOMS = [
    room("R-101", "oak", 14.5, 15.4),
    room("R-102", "tile", 6.2, 10.1),
    room("R-103", "", 8.0, 11.6),
    room("R-104", "oak", 15.2, 15.8),
    room("R-105", "tile", -1.0, 4.0),
]
REPORT = [
    "oak        29.70 m2  31.20 m skirting",
    "tile        5.20 m2  14.10 m skirting",
    "R-103: missing finish",
    "R-105: area must be positive",
    "5 rooms, 2 problems",
]


def test_parse_room():
    assert task.parse_room("R-101;oak;14.5;15.4\n") == ROOMS[0]
    assert [task.parse_room(line) for line in LINES] == ROOMS
    assert task.parse_room("R-103;;8;11.6")["finish"] == ""


def test_parse_room_errors():
    with pytest.raises(ValueError):
        task.parse_room("R-101;oak;14.5")
    with pytest.raises(ValueError):
        task.parse_room("R-101;oak;big;15.4")


def test_takeoff_totals():
    result = task.takeoff(ROOMS[:2] + ROOMS[3:4])
    assert result == {
        "oak": {"area": 29.7, "skirting": 31.2},
        "tile": {"area": 6.2, "skirting": 10.1},
    }


def test_takeoff_leaves_out_rooms_without_finish():
    assert "" not in task.takeoff(ROOMS)
    assert task.takeoff([]) == {}


def test_problems():
    assert task.problems(ROOMS) == [
        "R-103: missing finish",
        "R-105: area must be positive",
    ]
    both = room("R-9", "", 0.0, 3.0)
    assert task.problems([both]) == [
        "R-9: missing finish",
        "R-9: area must be positive",
    ]


def test_report_lines():
    assert task.report_lines(ROOMS) == REPORT


def test_report_lines_empty():
    assert task.report_lines([]) == ["0 rooms, 0 problems"]


def test_calculations_change_nothing_and_print_nothing(capsys):
    rooms = list(reversed(ROOMS))
    before = copy.deepcopy(rooms)
    task.takeoff(rooms)
    task.problems(rooms)
    task.report_lines(rooms)
    assert rooms == before
    assert capsys.readouterr().out == ""


def test_calculations_repeat():
    first = (
        task.takeoff(ROOMS),
        task.problems(ROOMS),
        task.report_lines(ROOMS),
    )
    again = (
        task.takeoff(ROOMS),
        task.problems(ROOMS),
        task.report_lines(ROOMS),
    )
    assert first == again


def test_read_rooms_skips_blanks_and_comments(tmp_path):
    path = tmp_path / "rooms.txt"
    path.write_text(
        "# id;finish;area;perimeter\n\n" + "\n".join(LINES) + "\n\n"
    )
    assert task.read_rooms(str(path)) == ROOMS


def test_main_prints_the_report(tmp_path, capsys):
    path = tmp_path / "rooms.txt"
    path.write_text("\n".join(LINES))
    task.main(str(path))
    assert capsys.readouterr().out.splitlines() == REPORT


def test_only_the_two_actions_touch_the_world():
    tree = ast.parse((HERE / f"{NAME}.py").read_text())
    for func in [
        n for n in tree.body if isinstance(n, ast.FunctionDef)
    ]:
        if func.name in ("read_rooms", "main"):
            continue
        for node in ast.walk(func):
            assert not isinstance(node, ast.Global), func.name
            if isinstance(node, ast.Call) and isinstance(
                node.func, ast.Name
            ):
                assert node.func.id not in ("print", "open", "input"), (
                    func.name
                )
