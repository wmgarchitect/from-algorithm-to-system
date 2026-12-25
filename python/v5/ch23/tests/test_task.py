"""Acceptance tests for the chapter 5.23 task: a runner that cannot
mistake a broken check for a clean model."""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import checks  # noqa: E402
import school  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))
PASS = ("R1", "a", "Door a", "pass")
FAIL = ("R1", "b", "Door b", "fail")
UNKNOWN = ("R2", "c", "Room c", "unknown")


def boom(given):
    raise ValueError("no such file")


def statuses(outcomes):
    return [(o.name, o.status) for o in outcomes]


def test_runs_in_order_and_hands_values_on():
    seen = []
    stages = [
        ("read", (), lambda given: seen.append("read") or 20),
        ("double", ("read",), lambda given: given["read"] * 2),
        (
            "both",
            ("read", "double"),
            lambda given: sorted(given.items()),
        ),
    ]
    out = task.run_stages(stages)
    assert statuses(out) == [
        ("read", "ok"),
        ("double", "ok"),
        ("both", "ok"),
    ]
    assert out[1].value == 40 and out[1].message == ""
    assert out[2].value == [("double", 40), ("read", 20)]
    assert seen == ["read"]


def test_a_stage_gets_only_what_it_needs():
    got = []
    stages = [
        ("a", (), lambda given: got.append(dict(given)) or 1),
        ("b", (), lambda given: got.append(dict(given)) or 2),
        ("c", ("b",), lambda given: got.append(dict(given)) or 3),
    ]
    task.run_stages(stages)
    assert got == [{}, {}, {"b": 2}]
    assert task.run_stages([]) == []


def test_an_error_is_recorded_and_the_rest_still_runs():
    stages = [
        ("rules", (), boom),
        ("clashes", (), lambda given: [PASS]),
    ]
    out = task.run_stages(stages)
    assert statuses(out) == [("rules", "error"), ("clashes", "ok")]
    assert out[0].value is None
    assert out[0].message == "ValueError: no such file"
    assert out[1].value == [PASS]


def test_what_needs_a_failed_stage_is_skipped_all_the_way_down():
    called = []
    stages = [
        ("read", (), boom),
        ("rules", ("read",), lambda given: called.append("rules")),
        ("report", ("rules",), lambda given: called.append("report")),
        ("ping", (), lambda given: "alive"),
    ]
    out = task.run_stages(stages)
    assert statuses(out) == [
        ("read", "error"),
        ("rules", "skipped"),
        ("report", "skipped"),
        ("ping", "ok"),
    ]
    assert called == []
    assert out[1].message == "needs read"
    assert out[2].message == "needs rules" and out[2].value is None


def test_skipped_names_the_first_need_that_is_missing():
    stages = [
        ("a", (), lambda given: 1),
        ("b", (), boom),
        ("c", ("a", "b", "z"), lambda given: 3),
        ("d", ("later",), lambda given: 4),
        ("later", (), lambda given: 5),
    ]
    out = task.run_stages(stages)
    assert statuses(out)[2:] == [
        ("c", "skipped"),
        ("d", "skipped"),
        ("later", "ok"),
    ]
    assert out[2].message == "needs b"
    assert out[3].message == "needs later"


def test_an_interrupt_is_not_swallowed():
    def stop(given):
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        task.run_stages([("a", (), stop), ("b", (), lambda given: 1)])


def test_exit_code_clean():
    out = task.run_stages(
        [
            ("rules", (), lambda given: [PASS, UNKNOWN]),
            ("clashes", (), lambda given: []),
        ]
    )
    assert task.exit_code(out, ("rules", "clashes")) == 0
    assert task.exit_code([], ()) == 0


def test_exit_code_failures():
    out = task.run_stages(
        [
            ("rules", (), lambda given: [PASS]),
            ("clashes", (), lambda given: [PASS, FAIL]),
        ]
    )
    assert task.exit_code(out, ("rules", "clashes")) == 1


def test_exit_code_a_broken_check_is_two():
    out = task.run_stages(
        [
            ("rules", (), boom),
            ("clashes", (), lambda given: [PASS]),
        ]
    )
    assert task.exit_code(out, ("rules", "clashes")) == 2
    out = task.run_stages(
        [
            ("rules", (), boom),
            ("clashes", (), lambda given: [FAIL]),
        ]
    )
    assert task.exit_code(out, ("rules", "clashes")) == 2
    skipped = task.run_stages([("report", ("rules",), lambda given: 1)])
    assert task.exit_code(skipped, ()) == 2


def test_exit_code_known_failures_do_not_count():
    other = ("R1", "x", "Door x", "fail")
    out = task.run_stages([("rules", (), lambda given: [FAIL, PASS])])
    assert task.exit_code(out, ("rules",), known={("R1", "b")}) == 0
    assert task.exit_code(out, ("rules",), known={("R2", "b")}) == 1
    out = task.run_stages([("rules", (), lambda given: [FAIL, other])])
    assert task.exit_code(out, ("rules",), known={("R1", "b")}) == 1


def test_only_checking_stages_are_read_for_findings():
    out = task.run_stages(
        [
            ("read", (), lambda given: object()),
            ("count", ("read",), lambda given: 12),
            ("rules", ("read",), lambda given: [FAIL]),
        ]
    )
    assert task.exit_code(out, ("rules",)) == 1
    assert task.exit_code(out, ()) == 0
    assert task.headline(out) == "3 ok, 0 error, 0 skipped"


def test_the_school_through_the_runner():
    def stages(reader):
        return [
            ("read", (), reader),
            (
                "requirements",
                ("read",),
                lambda given: checks.requirements(given["read"]),
            ),
            (
                "rules",
                ("read",),
                lambda given: checks.rules(given["read"]),
            ),
            (
                "clashes",
                ("read",),
                lambda given: checks.clashes(given["read"]),
            ),
        ]

    judged = ("requirements", "rules", "clashes")
    out = task.run_stages(stages(lambda given: school.build(1)))
    assert task.headline(out) == "4 ok, 0 error, 0 skipped"
    assert sum(len(o.value) for o in out[1:]) == 43
    assert task.exit_code(out, judged) == 1
    out = task.run_stages(stages(boom))
    assert task.headline(out) == "0 ok, 1 error, 3 skipped"
    assert task.exit_code(out, judged) == 2
