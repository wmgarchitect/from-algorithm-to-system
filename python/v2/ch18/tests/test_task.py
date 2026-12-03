"""Acceptance tests for the chapter 2.18 task: edit distance."""

import ast
import inspect
import os
import random
import sys
import time
from functools import cache
from importlib import import_module
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
edit_distance = task.edit_distance
suggest_layer = task.suggest_layer

STANDARD = ["A-WALL", "A-DOOR", "A-GLAZ"]


def reference(a, b):
    @cache
    def d(i, j):
        if i == 0 or j == 0:
            return i + j
        return min(
            d(i - 1, j) + 1,
            d(i, j - 1) + 1,
            d(i - 1, j - 1) + (a[i - 1] != b[j - 1]),
        )

    return d(len(a), len(b))


def test_one_insertion():
    assert edit_distance("A-WAL", "A-WALL") == 1


def test_vowels_dropped():
    assert edit_distance("WNDW", "WINDOW") == 2


def test_empty_strings():
    assert edit_distance("", "SLAB") == 4
    assert edit_distance("SLAB", "") == 4
    assert edit_distance("", "") == 0


def test_substitution_costs_one():
    assert edit_distance("A-WALL", "A-WELL") == 1
    assert edit_distance("kitten", "sitting") == 3


def test_matches_a_reference_on_random_words():
    rng = random.Random(18)
    for _ in range(300):
        a = "".join(rng.choices("ABCD-", k=rng.randint(0, 8)))
        b = "".join(rng.choices("ABCD-", k=rng.randint(0, 8)))
        assert edit_distance(a, b) == reference(a, b), (a, b)


def test_suggest_missing_letter():
    assert suggest_layer("A-WAL", STANDARD) == "A-WALL"
    assert suggest_layer("A-DOR", STANDARD) == "A-DOOR"


def test_nothing_close():
    assert suggest_layer("S-BEAM", STANDARD) is None


def test_case_is_ignored():
    assert suggest_layer("a-wal", STANDARD) == "A-WALL"
    assert suggest_layer("a-door", STANDARD) == "A-DOOR"


def test_tie_goes_to_the_first_standard_name():
    assert suggest_layer("A-DOAL", ["A-DOOL", "A-DOAR"]) == "A-DOOL"


def test_max_distance():
    assert suggest_layer("A-WX", STANDARD, max_distance=2) is None
    assert suggest_layer("A-WX", STANDARD, max_distance=3) == "A-WALL"


def test_long_names_are_fast():
    a = "A-" + "WALL" * 75
    b = "A-" + "WELL" * 75
    start = time.perf_counter()
    assert edit_distance(a, b) == 75
    assert time.perf_counter() - start < 1.0


def test_no_difflib():
    source = inspect.getsource(task)
    for n in ast.walk(ast.parse(source)):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in n.names] + [
                getattr(n, "module", "")
            ]
            assert "difflib" not in names
