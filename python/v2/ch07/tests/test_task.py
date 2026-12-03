"""Acceptance tests for the chapter 2.7 task: run_batch."""

import ast
import inspect
import os
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
run_batch = task.run_batch

FILES = ["a.ifc", "b.ifc", "c.ifc", "d.ifc"]


def failing(times):
    """A fake audit: each name fails times[name] times, then passes."""
    seen = {}

    def audit(name):
        seen[name] = seen.get(name, 0) + 1
        return seen[name] > times.get(name, 0)

    audit.calls = seen
    return audit


def test_passed_in_order_of_passing():
    passed, _, _ = run_batch(FILES, failing({"b.ifc": 1, "d.ifc": 5}))
    assert passed == ["a.ifc", "c.ifc", "b.ifc"]


def test_failed_after_three_attempts():
    _, failed, _ = run_batch(FILES, failing({"b.ifc": 1, "d.ifc": 5}))
    assert failed == ["d.ifc"]


def test_log_order():
    _, _, log = run_batch(FILES, failing({"b.ifc": 1, "d.ifc": 5}))
    assert [name[0] for name, _, _ in log] == list("abcdbdd")


def test_log_attempts_and_results():
    _, _, log = run_batch(FILES, failing({"b.ifc": 1, "d.ifc": 5}))
    assert [e for e in log if e[0] == "b.ifc"] == [
        ("b.ifc", 1, False),
        ("b.ifc", 2, True),
    ]
    assert [e[1:] for e in log if e[0] == "d.ifc"] == [
        (1, False),
        (2, False),
        (3, False),
    ]


def test_empty_batch():
    assert run_batch([], failing({})) == ([], [], [])


def test_single_attempt():
    audit = failing({"b.ifc": 1, "d.ifc": 5})
    passed, failed, log = run_batch(FILES, audit, max_attempts=1)
    assert passed == ["a.ifc", "c.ifc"]
    assert failed == ["b.ifc", "d.ifc"]
    assert len(log) == 4


def test_enough_attempts_to_pass():
    audit = failing({"b.ifc": 1, "d.ifc": 5})
    passed, failed, log = run_batch(FILES, audit, max_attempts=6)
    assert passed == ["a.ifc", "c.ifc", "b.ifc", "d.ifc"]
    assert failed == []
    assert log[-1] == ("d.ifc", 6, True)


def test_audit_called_once_per_log_entry():
    audit = failing({"b.ifc": 2, "c.ifc": 9})
    _, _, log = run_batch(FILES, audit)
    assert sum(audit.calls.values()) == len(log) == 8


def test_crash_counts_as_failure():
    def audit(name):
        if name == "broken.ifc":
            raise ValueError("cannot parse header")
        return True

    passed, failed, log = run_batch(["ok.ifc", "broken.ifc"], audit)
    assert passed == ["ok.ifc"]
    assert failed == ["broken.ifc"]
    assert log[-1] == ("broken.ifc", 3, False)


def test_duplicate_names_are_separate_jobs():
    passed, failed, log = run_batch(["x.ifc", "x.ifc"], lambda n: True)
    assert passed == ["x.ifc", "x.ifc"]
    assert [e[1] for e in log] == [1, 1]


def test_input_list_unchanged():
    names = list(FILES)
    run_batch(names, failing({"a.ifc": 9}))
    assert names == FILES


def test_no_pop0_no_sort():
    tree = ast.parse(inspect.getsource(run_batch))
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(
            n.func, ast.Attribute
        ):
            assert n.func.attr not in {"sort", "index", "insert"}
            if n.func.attr == "pop":
                assert not n.args, "pop(0) shifts every element"
        if isinstance(n, ast.Name):
            assert n.id != "sorted"
