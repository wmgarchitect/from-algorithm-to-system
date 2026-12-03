"""Acceptance tests for the chapter 2.17 task: plan_models, optimum."""

import copy
import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
plan_models = task.plan_models
optimum = task.optimum

RULES = {"fire", "doors", "levels", "names", "spaces", "glazing"}
MODELS = {
    "tower": (120.0, {"fire", "doors", "levels", "names"}),
    "villa": (20.0, {"doors", "names"}),
    "school": (60.0, {"spaces", "glazing", "levels"}),
    "kiosk": (5.0, {"glazing"}),
}


def covered(models, chosen):
    return set().union(*(models[n][1] for n in chosen))


def test_every_rule_covered_or_listed():
    chosen, _, left = plan_models(RULES, MODELS)
    assert covered(MODELS, chosen) | set(left) >= RULES


def test_uncovered_rules_listed_sorted():
    rules = RULES | {"zones", "clashes"}
    _, _, left = plan_models(rules, MODELS)
    assert left == ["clashes", "zones"]


def test_cheaper_of_two_equal_models():
    models = {"a": (50.0, {"x", "y"}), "b": (30.0, {"x", "y"})}
    assert plan_models({"x", "y"}, models) == (["b"], 30.0, [])


def test_cost_per_new_rule():
    chosen, cost, left = plan_models(RULES, MODELS)
    assert chosen == ["kiosk", "villa", "school", "tower"]
    assert cost == 205.0 and left == []


def test_only_new_rules_count():
    rules = {"a", "b", "c", "d"}
    models = {
        "big": (40.0, {"a", "b", "c"}),
        "again": (12.0, {"a", "b", "c"}),
        "last": (25.0, {"d"}),
    }
    chosen, cost, left = plan_models(rules, models)
    assert chosen == ["again", "last"] and cost == 37.0 and left == []


def test_ties_alphabetical():
    models = {"b": (10.0, {"x"}), "a": (10.0, {"x"})}
    assert plan_models({"x"}, models)[0] == ["a"]


def test_empty_rules_and_no_models():
    assert plan_models(set(), MODELS) == ([], 0.0, [])
    assert plan_models({"x"}, {}) == ([], 0.0, ["x"])


def test_greedy_can_lose():
    rules = set("abcdef")
    models = {
        "middle": (6.0, set("bcde")),
        "left": (5.0, set("abc")),
        "right": (5.0, set("def")),
    }
    _, greedy_cost, _ = plan_models(rules, models)
    names, best_cost = optimum(rules, models)
    assert names == ["left", "right"] and best_cost == 10.0
    assert greedy_cost > best_cost


def test_optimum_never_worse_than_greedy():
    rng = random.Random(17)
    for _ in range(40):
        rules = set(range(12))
        models = {
            f"m{i}": (
                float(rng.randint(1, 30)),
                set(rng.sample(range(12), rng.randint(1, 5))),
            )
            for i in range(9)
        }
        chosen, g_cost, left = plan_models(rules, models)
        names, o_cost = optimum(rules, models)
        reach = covered(models, models) & rules
        assert covered(models, names) >= reach
        assert o_cost <= g_cost and set(left) == rules - reach


def test_optimum_with_nothing_to_cover():
    assert optimum(set(), MODELS) == ([], 0.0)


def test_optimum_refuses_large_inputs():
    models = {f"m{i}": (1.0, {"x"}) for i in range(16)}
    with pytest.raises(ValueError):
        optimum({"x"}, models)


def test_inputs_unchanged():
    rules, models = set(RULES), copy.deepcopy(MODELS)
    plan_models(rules, models)
    optimum(rules, models)
    assert rules == RULES and models == MODELS
