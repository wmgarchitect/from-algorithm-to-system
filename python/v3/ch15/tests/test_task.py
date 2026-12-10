"""Acceptance tests for the chapter 3.15 task: decision records."""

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

BODY = (
    "\n## Context\nWhy.\n\n## Decision\nWhat.\n\n## Consequences\nSo.\n"
)


def adr(n, title, status, supersedes="", body=BODY):
    head = f"# ADR-{n:04}: {title}\n\nDate: 2026-01-{n:02}\n"
    head += f"Status: {status}\n"
    if supersedes:
        head += f"Supersedes: {supersedes}\n"
    return task.parse_adr(head + body)


def test_parse_a_full_record():
    text = (
        "# ADR-0003: Run as a pyRevit button\n\nDate: 2026-09-14\n"
        "Status: Accepted\nSupersedes: ADR-0001, ADR-0002\n\n"
        "## Context\nDesigners want feedback.\n\n"
        "## Decision\nA button.\n\n"
        "## Consequences\nInstall pyRevit.\nResults are immediate.\n"
    )
    a = task.parse_adr(text)
    assert a["number"] == 3 and a["title"] == "Run as a pyRevit button"
    assert a["date"] == "2026-09-14" and a["status"] == "accepted"
    assert a["supersedes"] == [1, 2] and a["superseded_by"] == []
    assert a["sections"]["Consequences"] == (
        "Install pyRevit.\nResults are immediate."
    )


def test_parse_statuses():
    assert adr(1, "A", "Superseded by ADR-0007")["superseded_by"] == [7]
    assert (
        adr(1, "A", "Superseded by ADR-0007")["status"] == "superseded"
    )
    assert adr(2, "B", "proposed")["status"] == "proposed"
    assert adr(3, "C", "Rejected")["status"] == "Rejected"


def test_parse_refuses_other_text():
    with pytest.raises(ValueError):
        task.parse_adr("# Meeting notes\n")


def test_a_clean_log_has_no_problems():
    log = [
        adr(1, "A", "Superseded by ADR-0002"),
        adr(2, "B", "Accepted"),
    ]
    assert task.problems(log) == []


def test_problems_in_order():
    log = [
        adr(1, "A", "Accepted", body="\n## Context\nx\n"),
        adr(1, "A again", "Accepted"),
        adr(2, "B", "Maybe"),
        adr(3, "C", "Accepted", supersedes="ADR-0009"),
        adr(4, "D", "Superseded"),
    ]
    assert task.problems(log) == [
        "ADR-0001: duplicate number",
        "ADR-0001: missing section Consequences",
        "ADR-0001: missing section Decision",
        "ADR-0002: unknown status 'Maybe'",
        "ADR-0003: links to unknown ADR-0009",
        "ADR-0004: superseded but says by whom nowhere",
    ]


def test_superseded_named_from_the_other_side_is_fine():
    log = [
        adr(1, "A", "Superseded"),
        adr(2, "B", "Accepted", "ADR-0001"),
    ]
    assert task.problems(log) == []


def test_current_with_links_on_both_sides():
    log = [
        adr(1, "A", "Superseded by ADR-0003"),
        adr(2, "B", "Accepted"),
        adr(3, "C", "Accepted", supersedes="ADR-0001"),
        adr(4, "D", "Proposed"),
    ]
    assert task.current(log) == [2, 3]


def test_current_when_only_the_newer_record_says_so():
    log = [adr(1, "A", "Accepted"), adr(2, "B", "Accepted", "ADR-0001")]
    assert task.current(log) == [2]


def test_a_proposed_successor_does_not_replace_anything():
    log = [adr(1, "A", "Accepted"), adr(2, "B", "Proposed", "ADR-0001")]
    assert task.current(log) == [1]


def test_index():
    log = [
        adr(2, "B", "Accepted"),
        adr(1, "A", "Superseded by ADR-0002"),
    ]
    assert task.index(log) == [
        "| ADR | Title | Status |",
        "|---|---|---|",
        "| 0001 | A | Superseded by 0002 |",
        "| 0002 | B | Accepted |",
    ]


def test_random_logs():
    rng = random.Random(315)
    for _ in range(40):
        n = rng.randint(2, 12)
        log, replaced = [], set()
        for k in range(1, n + 1):
            older = [j for j in range(1, k) if j not in replaced]
            if older and rng.random() < 0.4:
                old = rng.choice(older)
                replaced.add(old)
                log.append(adr(k, f"T{k}", "Accepted", f"ADR-{old:04}"))
            else:
                log.append(adr(k, f"T{k}", "Accepted"))
        rng.shuffle(log)
        assert task.current(log) == sorted(
            set(range(1, n + 1)) - replaced
        )
        assert task.problems(log) == []


def test_inputs_are_not_changed():
    log = [
        adr(1, "A", "Superseded by ADR-0002"),
        adr(2, "B", "Accepted"),
    ]
    before = copy.deepcopy(log)
    task.problems(log)
    task.current(log)
    task.index(log)
    assert log == before
