"""Acceptance tests for the chapter 2.11 task: audit_hierarchy."""

import copy
import os
import sys
import time
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
audit_hierarchy = task.audit_hierarchy


def rec(id_, parent, kind):
    return {"id": id_, "parent": parent, "kind": kind, "name": id_}


def sound():
    return [
        rec("S", None, "site"),
        rec("A", "S", "building"),
        rec("B", "S", "building"),
        rec("A0", "A", "storey"),
        rec("A1", "A", "storey"),
        rec("B0", "B", "storey"),
        rec("lobby", "A0", "space"),
        rec("shop", "A0", "space"),
        rec("flat1", "A1", "space"),
        rec("hall", "B0", "space"),
        rec("d1", "lobby", "element"),
        rec("w1", "flat1", "element"),
    ]


def audit(records):
    return sorted(audit_hierarchy(records))


def test_sound_hierarchy():
    assert audit(sound()) == []


def test_orphan():
    data = sound() + [rec("x", "ghost", "space")]
    assert audit(data) == [("orphan", "x")]


def test_bad_parent_kind():
    data = sound() + [rec("atrium", "A", "space")]
    assert audit(data) == [("bad_parent_kind", "atrium")]


def test_unknown_kind():
    issues = audit(sound() + [rec("st1", "A0", "stair")])
    assert ("unknown_kind", "st1") in issues


def test_two_record_cycle():
    data = sound() + [rec("p", "q", "space"), rec("q", "p", "space")]
    issues = audit(data)
    assert ("cycle", "p") in issues and ("cycle", "q") in issues


def test_self_parent_is_a_cycle():
    issues = audit(sound() + [rec("z", "z", "space")])
    assert ("cycle", "z") in issues


def test_tail_into_a_cycle_is_not_on_it():
    data = sound() + [
        rec("p", "q", "space"),
        rec("q", "p", "space"),
        rec("t", "p", "element"),
    ]
    cycle = [i for i in audit(data) if i[0] == "cycle"]
    assert cycle == [("cycle", "p"), ("cycle", "q")]


def test_multiple_roots():
    data = sound() + [rec("S2", None, "site")]
    assert audit(data) == [
        ("multiple_roots", "S"),
        ("multiple_roots", "S2"),
    ]


def test_duplicate_id():
    data = sound() + [rec("A1", "B", "storey")]
    assert audit(data) == [("duplicate_id", "A1")]


def test_records_unchanged():
    data = sound() + [rec("p", "q", "space"), rec("q", "p", "space")]
    before = copy.deepcopy(data)
    audit_hierarchy(data)
    assert data == before


def test_wide_model_is_fast():
    data = sound() + [
        rec(f"e{i}", "lobby", "element") for i in range(100_000)
    ]
    start = time.perf_counter()
    assert audit(data) == []
    assert time.perf_counter() - start < 2.0


def test_deep_chain_is_linear():
    data = [rec("n0", None, "site")]
    data += [
        rec(f"n{i}", f"n{i - 1}", "space") for i in range(1, 20_000)
    ]
    start = time.perf_counter()
    issues = audit_hierarchy(data)
    assert len(issues) == 19_999
    assert all(kind == "bad_parent_kind" for kind, _ in issues[1:])
    assert time.perf_counter() - start < 2.0
