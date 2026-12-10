"""Acceptance tests for the chapter 3.2 task: a refactored check."""

import ast
import copy
import os
import subprocess
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
NAME = os.environ.get("TASK_MODULE", "task")
task = import_module(NAME)

HAB = ("bedroom", "living", "kitchen", "study")
FILES = {
    "sample": (HERE / "spaces.txt").read_text(),
    "edge": "A;10;1;study\nB;10;0.999;Study\nC;4;0;store\n\n",
    "empty": "",
}


def space(name, floor, glazing, use):
    return {
        "name": name,
        "floor": floor,
        "glazing": glazing,
        "use": use,
    }


BED = space("Bed 1", 14.0, 1.8, "Bedroom")


def legacy_output(text, tmp_path):
    path = tmp_path / "in.txt"
    path.write_text(text)
    run = subprocess.run(
        [sys.executable, str(HERE / "legacy_daylight.py"), str(path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return path, run.stdout


def test_parse_space():
    assert task.parse_space("Bed 1;14.0;1.8;Bedroom\n") == BED
    with pytest.raises(ValueError):
        task.parse_space("Bed 1;14.0;1.8")
    with pytest.raises(ValueError):
        task.parse_space("Bed 1;big;1.8;Bedroom")


def test_glazing_ratio():
    assert task.glazing_ratio(space("A", 20.0, 2.5, "living")) == 12.5


def test_needs_daylight_ignores_capitals():
    assert task.needs_daylight(BED, HAB)
    assert not task.needs_daylight(space("H", 7, 0, "Hall"), HAB)


def test_space_lines():
    assert task.space_line(BED, 10.0, HAB) == "Bed 1: 12.9 % ok"
    assert task.space_line(BED, 15.0, HAB) == "Bed 1: 12.9 % FAIL"
    hall = space("Hall", 7.5, 0.0, "circulation")
    assert task.space_line(hall, 10.0, HAB) == "Hall: no requirement"


@pytest.mark.parametrize("key", sorted(FILES))
def test_main_prints_what_the_legacy_prints(key, tmp_path, capsys):
    path, want = legacy_output(FILES[key], tmp_path)
    task.main(str(path))
    assert capsys.readouterr().out == want


def test_report_lines_match_the_legacy(tmp_path):
    _, want = legacy_output(FILES["sample"], tmp_path)
    spaces = task.read_spaces(str(HERE / "spaces.txt"))
    assert task.report_lines(spaces, 10.0, HAB) == want.splitlines()


def test_a_second_run_prints_the_same(tmp_path, capsys):
    path, want = legacy_output(FILES["sample"], tmp_path)
    task.main(str(path))
    task.main(str(path))
    assert capsys.readouterr().out == want + want


def test_minimum_and_uses_are_arguments():
    spaces = [BED, space("Den", 9.0, 0.5, "den")]
    lines = task.report_lines(spaces, 15.0, HAB + ("den",))
    assert lines == [
        "Bed 1: 12.9 % FAIL",
        "Den: 5.6 % FAIL",
        "2 of 2 habitable spaces below 15 %",
    ]


def test_calculations_change_nothing_and_print_nothing(capsys):
    spaces = [BED, space("Hall", 7.5, 0.0, "circulation")]
    before = copy.deepcopy(spaces)
    task.report_lines(spaces, 10.0, HAB)
    task.space_line(BED, 10.0, HAB)
    assert spaces == before
    assert capsys.readouterr().out == ""


def test_no_shared_mutable_state():
    tree = ast.parse((HERE / f"{NAME}.py").read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            assert not isinstance(
                node.value, (ast.List, ast.Dict, ast.Set)
            )
        if isinstance(node, ast.FunctionDef):
            assert not any(
                isinstance(n, ast.Global) for n in ast.walk(node)
            ), node.name
            if node.name in ("read_spaces", "main"):
                continue
            for n in ast.walk(node):
                if isinstance(n, ast.Call) and isinstance(
                    n.func, ast.Name
                ):
                    assert n.func.id not in ("print", "open"), node.name
