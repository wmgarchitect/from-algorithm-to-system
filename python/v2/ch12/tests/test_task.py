"""Acceptance tests for the chapter 2.12 task: AVL deletion."""

import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
BalancedIndex = task.BalancedIndex


def check(node):
    """Recompute heights; assert stored heights and the AVL rule."""
    if node is None:
        return 0
    lh, rh = check(node.left), check(node.right)
    assert node.height == 1 + max(lh, rh), f"stale height at {node.key}"
    assert abs(lh - rh) <= 1, f"unbalanced at {node.key}"
    return 1 + max(lh, rh)


def build(keys):
    t = BalancedIndex()
    for k in keys:
        t.insert(k)
    return t


def test_delete_leaf():
    t = build([20, 10, 30])
    t.delete(10)
    assert list(t) == [20, 30] and len(t) == 2
    check(t.root)


def test_delete_node_with_one_child():
    t = build([20, 10, 30, 40])
    t.delete(30)
    assert list(t) == [10, 20, 40]
    check(t.root)


def test_delete_root_with_two_children():
    t = build([20, 10, 30, 5, 15, 25, 35])
    t.delete(20)
    assert list(t) == [5, 10, 15, 25, 30, 35]
    check(t.root)


def test_missing_key_raises():
    t = build([1, 2, 3])
    with pytest.raises(KeyError):
        t.delete(9)
    assert len(t) == 3


def test_delete_everything():
    keys = list(range(50))
    t = build(keys)
    for k in keys:
        t.delete(k)
    assert t.root is None and len(t) == 0


def test_rebalances_after_deleting_from_the_short_side():
    t = build([20, 10, 30, 25, 40])
    t.delete(10)
    check(t.root)
    assert t.height() == 3


def test_successor_path_is_rebalanced():
    t = build([30, 79, 39, 12, 91, 66, 97])
    t.delete(39)
    check(t.root)
    assert 39 not in t and len(t) == 6


def test_random_deletions_keep_balance():
    rng = random.Random(1)
    for _ in range(40):
        keys = rng.sample(range(500), 120)
        t = build(keys)
        for k in rng.sample(keys, 80):
            t.delete(k)
            check(t.root)


def test_matches_a_set_model():
    rng = random.Random(2)
    t, model = BalancedIndex(), set()
    for _ in range(4000):
        k = rng.randrange(300)
        if k in model and rng.random() < 0.5:
            t.delete(k)
            model.discard(k)
        else:
            t.insert(k)
            model.add(k)
    assert list(t) == sorted(model) and len(t) == len(model)
    check(t.root)


def test_height_stays_logarithmic():
    t = build(range(20_000))
    for k in range(0, 20_000, 2):
        t.delete(k)
    check(t.root)
    assert t.height() <= 20


def test_search_still_works():
    t = build(range(100))
    for k in range(0, 100, 3):
        t.delete(k)
    assert all((k in t) == (k % 3 != 0) for k in range(100))


def test_strings():
    t = build(["07-003", "07-001", "08-010", "07-002", "09-001"])
    t.delete("07-001")
    t.delete("08-010")
    assert list(t) == ["07-002", "07-003", "09-001"]
    check(t.root)
