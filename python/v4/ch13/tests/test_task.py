"""Acceptance tests for the chapter 4.13 task: WFC."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

OPP = {"E": "W", "W": "E", "N": "S", "S": "N"}
STEP = {"E": (1, 0), "W": (-1, 0), "N": (0, 1), "S": (0, -1)}


def rules(pairs, tiles):
    allowed = {t: {d: set() for d in "EWNS"} for t in tiles}
    for a, d, b in pairs:
        allowed[a][d].add(b)
        allowed[b][OPP[d]].add(a)
    return allowed


def same(tiles):
    return rules({(t, d, t) for t in tiles for d in "EWNS"}, tiles)


def differ(tiles):
    return rules(
        {
            (a, d, b)
            for a in tiles
            for b in tiles
            if a != b
            for d in "EWNS"
        },
        tiles,
    )


GARDEN = ["grass", "path", "pave"]
NEAR = [("grass", "grass"), ("grass", "path"), ("path", "path"),
        ("path", "pave"), ("pave", "pave")]  # fmt: skip
GARDEN_RULES = rules(
    {(a, d, b) for a, b in NEAR for d in "EWNS"}, GARDEN
)


def valid(grid, w, h, allowed):
    for c, t in enumerate(grid):
        x, y = c % w, c // w
        for d, (dx, dy) in STEP.items():
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h:
                if grid[ny * w + nx] not in allowed[t][d]:
                    return False
    return True


def slow_fixpoint(domains, w, h, allowed):
    doms = [set(d) for d in domains]
    changed = True
    while changed:
        changed = False
        for c in range(w * h):
            x, y = c % w, c // w
            for d, (dx, dy) in STEP.items():
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h:
                    n = ny * w + nx
                    sup = set().union(*(allowed[t][d] for t in doms[c]))
                    if doms[n] - sup:
                        doms[n] &= sup
                        changed = True
    return None if any(not d for d in doms) else doms


def test_nothing_to_remove():
    doms = [set(GARDEN) for _ in range(6)]
    assert task.propagate(doms, 3, 2, GARDEN_RULES) == doms


def test_a_constraint_travels_the_whole_strip():
    al = same(["a", "b"])
    doms = [{"a", "b"} for _ in range(8)]
    doms[7] = {"b"}
    assert task.propagate(doms, 8, 1, al) == [{"b"}] * 8


def test_contradiction_gives_none():
    al = same(["a", "b"])
    doms = [{"a"}, {"a", "b"}, {"a", "b"}, {"b"}]
    assert task.propagate(doms, 4, 1, al) is None


def test_propagation_reaches_the_same_fixpoint_as_slow_sweeps():
    rng = random.Random(131)
    tiles = list("abcd")
    for _ in range(60):
        pairs = {(a, d, b) for a in tiles for b in tiles for d in "EWNS"
                 if rng.random() < 0.5}  # fmt: skip
        al = rules(pairs, tiles)
        w, h = rng.randint(1, 5), rng.randint(1, 5)
        doms = [
            set(rng.sample(tiles, rng.randint(1, 4)))
            for _ in range(w * h)
        ]
        assert task.propagate(doms, w, h, al) == slow_fixpoint(
            doms, w, h, al
        )


def test_propagate_leaves_its_input_alone():
    doms = [{"a", "b"} for _ in range(4)]
    doms[3] = {"b"}
    keep = copy.deepcopy(doms)
    task.propagate(doms, 4, 1, same(["a", "b"]))
    assert doms == keep


def test_checkerboard():
    al = differ(["x", "o"])
    grid = task.collapse(5, 4, ["x", "o"], al, seed=1)
    assert grid is not None and valid(grid, 5, 4, al)


def test_same_seed_same_result():
    a = task.collapse(6, 5, GARDEN, GARDEN_RULES, seed=42)
    b = task.collapse(6, 5, GARDEN, GARDEN_RULES, seed=42)
    assert a == b and valid(a, 6, 5, GARDEN_RULES)


def test_fixed_cells_are_kept():
    grid = task.collapse(4, 3, GARDEN, GARDEN_RULES, seed=3,
                         fixed={0: "pave", 11: "grass"})  # fmt: skip
    assert grid[0] == "pave" and grid[11] == "grass"
    assert valid(grid, 4, 3, GARDEN_RULES)


def test_impossible_fixed_cells_give_none():
    fixed = {0: "pave", 1: "grass"}
    assert task.collapse(3, 1, GARDEN, GARDEN_RULES, 0, fixed) is None


def test_many_seeds_give_valid_gardens():
    results = [
        task.collapse(7, 6, GARDEN, GARDEN_RULES, s) for s in range(30)
    ]
    assert all(
        g is None or valid(g, 7, 6, GARDEN_RULES) for g in results
    )
    assert sum(g is not None for g in results) == 30


def test_exact_result_for_a_known_seed():
    grid = task.collapse(4, 3, GARDEN, GARDEN_RULES, seed=3)
    assert grid == [
        "grass",
        "grass",
        "path",
        "pave",
        "path",
        "grass",
        "grass",
        "path",
        "path",
        "path",
        "grass",
        "grass",
    ]


def test_one_cell():
    assert task.collapse(1, 1, ["only"], same(["only"]), seed=0) == [
        "only"
    ]
