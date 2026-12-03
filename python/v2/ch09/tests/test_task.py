"""Acceptance tests for the chapter 2.9 task: merge_sort_by."""

import ast
import inspect
import math
import os
import random
import sys
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
merge_sort_by = task.merge_sort_by


class Counted:
    """A number that counts every comparison made on it."""

    count = 0

    def __init__(self, v):
        self.v = v

    def __lt__(self, other):
        Counted.count += 1
        return self.v < other.v

    def __gt__(self, other):
        Counted.count += 1
        return self.v > other.v

    def __le__(self, other):
        Counted.count += 1
        return self.v <= other.v

    def __ge__(self, other):
        Counted.count += 1
        return self.v >= other.v


PANELS = [
    ("P-01", 1200),
    ("P-02", 900),
    ("P-03", 1500),
    ("P-04", 1200),
    ("P-05", 600),
    ("P-06", 900),
    ("P-07", 1200),
]


def width(p):
    return p[1]


def test_numbers_ascending():
    assert merge_sort_by([5, 3, 8, 1, 9, 2]) == [1, 2, 3, 5, 8, 9]


def test_numbers_descending():
    assert merge_sort_by([5, 3, 8, 1], reverse=True) == [8, 5, 3, 1]


def test_empty_and_single():
    assert merge_sort_by([]) == []
    assert merge_sort_by([7]) == [7]


def test_returns_new_list_and_leaves_input():
    data = [3, 1, 2]
    out = merge_sort_by(data)
    assert out == [1, 2, 3] and data == [3, 1, 2] and out is not data


def test_stable_ascending():
    ids = [p[0] for p in merge_sort_by(PANELS, key=width)]
    assert ids == [
        "P-05",
        "P-02",
        "P-06",
        "P-01",
        "P-04",
        "P-07",
        "P-03",
    ]


def test_stable_descending():
    ids = [p[0] for p in merge_sort_by(PANELS, key=width, reverse=True)]
    assert ids == [
        "P-03",
        "P-01",
        "P-04",
        "P-07",
        "P-02",
        "P-06",
        "P-05",
    ]


def test_matches_sorted_on_random_lists():
    rng = random.Random(9)
    for _ in range(200):
        items = [
            (rng.randint(0, 5), i) for i in range(rng.randint(0, 30))
        ]
        assert merge_sort_by(items, key=lambda t: t[0]) == sorted(
            items, key=lambda t: t[0]
        )


def test_matches_sorted_reverse_on_random_lists():
    rng = random.Random(10)
    for _ in range(200):
        items = [
            (rng.randint(0, 5), i) for i in range(rng.randint(0, 30))
        ]
        assert merge_sort_by(
            items, key=lambda t: t[0], reverse=True
        ) == sorted(items, key=lambda t: t[0], reverse=True)


def test_n_log_n_comparisons_on_shuffled_input():
    n = 1024
    values = [Counted(v) for v in random.Random(3).sample(range(n), n)]
    Counted.count = 0
    out = merge_sort_by(values)
    assert [c.v for c in out] == list(range(n))
    assert Counted.count <= n * math.ceil(math.log2(n))


def test_n_log_n_comparisons_on_sorted_input():
    n = 1024
    values = [Counted(v) for v in range(n)]
    Counted.count = 0
    merge_sort_by(values, reverse=True)
    assert Counted.count <= n * math.ceil(math.log2(n))


def test_large_input():
    data = random.Random(5).choices(range(1000), k=50_000)
    assert merge_sort_by(data) == sorted(data)


def test_no_builtin_sorting():
    source = inspect.getsource(task)
    for n in ast.walk(ast.parse(source)):
        if isinstance(n, ast.Name):
            assert n.id != "sorted"
        if isinstance(n, ast.Attribute):
            assert n.attr != "sort"
