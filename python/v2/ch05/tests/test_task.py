"""Acceptance tests for the chapter 2.5 task: InstallSequence."""

import ast
import inspect
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
InstallSequence = task.InstallSequence

METHODS = [
    "add_last",
    "current",
    "step_forward",
    "step_back",
    "insert_after_current",
    "remove_current",
]


def make(*panels):
    seq = InstallSequence()
    for p in panels:
        seq.add_last(p)
    return seq


def forward_all(seq):
    """Rewind to the head, then read every panel to the tail."""
    while seq.step_back():
        pass
    out = [seq.current()]
    while seq.step_forward():
        out.append(seq.current())
    return out


def backward_all(seq):
    """Go to the tail, then read every panel back to the head."""
    while seq.step_forward():
        pass
    out = [seq.current()]
    while seq.step_back():
        out.append(seq.current())
    return out


def test_first_panel_is_current():
    seq = make("P-01", "P-02", "P-03", "P-04")
    assert seq.current() == "P-01"


def test_step_forward_twice():
    seq = make("P-01", "P-02", "P-03", "P-04")
    assert seq.step_forward() is True
    assert seq.step_forward() is True
    assert seq.current() == "P-03"


def test_no_step_past_either_end():
    seq = make("P-01", "P-02")
    assert seq.step_back() is False
    assert seq.current() == "P-01"
    seq.step_forward()
    assert seq.step_forward() is False
    assert seq.current() == "P-02"


def test_insert_after_current_keeps_cursor():
    seq = make("P-01", "P-02", "P-03", "P-04")
    seq.step_forward()
    seq.step_forward()
    seq.insert_after_current("P-03R")
    assert seq.current() == "P-03"
    assert seq.step_forward() and seq.current() == "P-03R"
    assert forward_all(seq) == ["P-01", "P-02", "P-03", "P-03R", "P-04"]


def test_insert_after_tail_becomes_tail():
    seq = make("P-01", "P-02")
    seq.step_forward()
    seq.insert_after_current("P-03")
    seq.add_last("P-04")
    assert forward_all(seq) == ["P-01", "P-02", "P-03", "P-04"]


def test_remove_middle_moves_to_next():
    seq = make("P-01", "P-02", "P-03", "P-04")
    seq.step_forward()
    assert seq.remove_current() == "P-02"
    assert seq.current() == "P-03"
    assert forward_all(seq) == ["P-01", "P-03", "P-04"]


def test_remove_tail_moves_to_previous():
    seq = make("P-01", "P-02", "P-03")
    seq.step_forward()
    seq.step_forward()
    assert seq.remove_current() == "P-03"
    assert seq.current() == "P-02"
    seq.add_last("P-05")
    assert forward_all(seq) == ["P-01", "P-02", "P-05"]


def test_remove_head():
    seq = make("P-01", "P-02", "P-03")
    assert seq.remove_current() == "P-01"
    assert seq.current() == "P-02"
    assert seq.step_back() is False


def test_empty_sequence():
    seq = make("P-01")
    seq.remove_current()
    with pytest.raises(ValueError):
        seq.current()
    with pytest.raises(ValueError):
        seq.remove_current()
    assert seq.step_forward() is False
    assert seq.step_back() is False
    seq.add_last("P-02")
    assert seq.current() == "P-02"
    seq.insert_after_current("P-03")
    assert forward_all(seq) == ["P-02", "P-03"]


def test_links_agree_both_ways():
    seq = make("P-01", "P-02", "P-03", "P-04")
    seq.step_forward()
    seq.insert_after_current("P-02A")
    seq.step_forward()
    seq.step_forward()
    seq.insert_after_current("P-03A")
    seq.remove_current()
    seq.add_last("P-05")
    ahead = forward_all(seq)
    assert ahead == ["P-01", "P-02", "P-02A", "P-03A", "P-04", "P-05"]
    assert backward_all(seq) == ahead[::-1]


def test_insert_then_step_back():
    seq = make("P-01", "P-02", "P-03")
    seq.insert_after_current("P-01A")
    seq.step_forward()
    seq.step_forward()
    assert seq.current() == "P-02"
    assert seq.step_back() is True
    assert seq.current() == "P-01A"


def test_no_loops_and_no_python_lists():
    tree = ast.parse(inspect.getsource(InstallSequence))
    loops = (ast.For, ast.While, ast.ListComp, ast.GeneratorExp)
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name in METHODS:
            found = [n for n in ast.walk(fn) if isinstance(n, loops)]
            assert not found, fn.name
    seq = make("P-01", "P-02", "P-03")
    for value in vars(seq).values():
        assert not isinstance(value, (list, tuple, dict, set)), value
