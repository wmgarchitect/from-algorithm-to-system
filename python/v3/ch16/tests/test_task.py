"""Acceptance tests for the chapter 3.16 task: an automation backlog."""

import copy
import itertools
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def req(name, build, minutes, uses, people, upkeep, ramp=0):
    return {
        "name": name,
        "build_h": build,
        "minutes": minutes,
        "uses": uses,
        "people": people,
        "upkeep_h": upkeep,
        "ramp": ramp,
    }


SHEETS = req("sheets", 40, 20, 6, 8, 2)


def test_monthly_saving():
    assert task.monthly_saving(SHEETS) == 16.0
    assert task.monthly_saving(req("x", 1, 30, 1, 1, 0)) == 0.5


def test_adoption():
    assert task.adoption(1, 4) == 0.25
    assert task.adoption(4, 4) == task.adoption(9, 4) == 1.0
    assert task.adoption(1, 0) == task.adoption(1, 1) == 1.0


def test_net_value():
    assert task.net_value(SHEETS, 24) == 296.0
    assert task.net_value({**SHEETS, "ramp": 6}, 24) == 256.0
    assert task.net_value(SHEETS, 0) == -40


def test_payback_month():
    assert task.payback_month(SHEETS) == 3
    assert task.payback_month({**SHEETS, "ramp": 6}) == 6
    assert task.payback_month({**SHEETS, "people": 1}) is None


def test_payback_on_the_exact_month():
    assert task.payback_month(req("x", 30, 60, 10, 1, 0)) == 3


def test_choose_fits_the_budget_and_skips_losers():
    loser = req("loser", 10, 1, 1, 1, 1)
    assert task.choose([SHEETS, loser], 100, 24) == ["sheets"]
    assert task.choose([SHEETS], 39, 24) == []


def test_choose_is_not_greedy():
    # best value per hour is "a", but "b" + "c" fill the budget better
    a = req("a", 60, 60, 10, 1, 0)  # 240 - 60 = 180 over 24 months
    b = req("b", 50, 40, 9, 1, 0)  # 144 - 50 = 94
    c = req("c", 50, 40, 9, 1, 0)
    assert task.net_value(a, 24) / 60 > task.net_value(b, 24) / 50
    assert task.choose([a, b, c], 100, 24) == ["b", "c"]


def best_total(reqs, budget, months):
    best = 0.0
    for k in range(len(reqs) + 1):
        for combo in itertools.combinations(reqs, k):
            if sum(r["build_h"] for r in combo) <= budget:
                vals = [task.net_value(r, months) for r in combo]
                if all(v > 0 for v in vals):
                    best = max(best, sum(vals))
    return round(best, 1)


def test_random_backlogs_against_brute_force():
    rng = random.Random(316)
    for _ in range(60):
        reqs = [
            req(
                f"r{i}",
                rng.randint(5, 80),
                rng.randint(1, 60),
                rng.randint(1, 10),
                rng.randint(1, 8),
                rng.choice([0, 0.5, 1, 3]),
                rng.randint(0, 6),
            )
            for i in range(rng.randint(1, 8))
        ]
        budget, months = rng.randint(20, 200), rng.choice([12, 24, 36])
        names = task.choose(reqs, budget, months)
        chosen = [r for r in reqs if r["name"] in names]
        assert names == sorted(names)
        assert sum(r["build_h"] for r in chosen) <= budget
        assert all(task.net_value(r, months) > 0 for r in chosen)
        total = round(sum(task.net_value(r, months) for r in chosen), 1)
        assert total == best_total(reqs, budget, months)


def test_empty_backlog():
    assert task.choose([], 100, 24) == []


def test_inputs_are_not_changed():
    reqs = [SHEETS, req("x", 10, 5, 5, 5, 0)]
    before = copy.deepcopy(reqs)
    task.choose(reqs, 50, 24)
    task.net_value(reqs[0], 12)
    task.payback_month(reqs[1])
    assert reqs == before


def test_net_value_rounds():
    r = req("x", 1, 1, 1, 1, 0)
    assert task.net_value(r, 7) == pytest.approx(-0.9)


def test_value_grows_with_horizon_for_a_good_tool():
    values = [task.net_value(SHEETS, m) for m in (6, 12, 24, 36)]
    assert values == sorted(values)
