"""Acceptance tests for the chapter 2.19 task: panel hours."""

import copy
import math
import os
import random
import sys
import time
from importlib import import_module
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
task = import_module(os.environ.get("TASK_MODULE", "task"))
estimate_hours = task.estimate_hours
loo_error = task.loo_error


def p(area, openings, curved, hours=None):
    d = {"area": area, "openings": openings, "curved": curved}
    if hours is not None:
        d["hours"] = hours
    return d


DONE = [
    p(2.4, 0, 0, 3.0),
    p(2.6, 1, 0, 4.5),
    p(3.1, 0, 0, 3.5),
    p(2.2, 0, 1, 7.0),
    p(3.0, 1, 1, 9.5),
    p(1.8, 0, 0, 2.5),
]


def test_exact_match_with_k_1():
    assert estimate_hours(DONE, p(3.0, 1, 1), 1) == 9.5


def test_mean_of_k():
    got = estimate_hours(DONE, p(2.5, 0, 0), 2)
    assert got == pytest.approx((3.0 + 3.5) / 2)


def test_features_are_scaled():
    done = [p(2.0, 0, 0, 3.0), p(30.0, 1, 0, 9.0), p(29.0, 0, 0, 6.0)]
    # unscaled, area would dominate and pick the 29 m2 panel
    assert estimate_hours(done, p(26.0, 1, 0), 1) == 9.0


def test_scaled_over_done_only():
    done = [p(2.0, 0, 0, 3.0), p(3.0, 1, 0, 6.0)]
    assert estimate_hours(done, p(10.0, 0, 0), 1) == 6.0


def test_feature_without_spread():
    done = [p(2.0, 0, 0, 3.0), p(3.0, 0, 0, 6.0)]
    assert estimate_hours(done, p(2.9, 0, 1), 1) == 6.0


def test_ties_go_to_the_first_listed():
    done = [p(2.0, 0, 0, 1.0), p(4.0, 0, 0, 2.0), p(3.0, 1, 0, 9.0)]
    assert estimate_hours(done, p(3.0, 0, 0), 1) == 1.0


def test_bad_k():
    with pytest.raises(ValueError, match="6"):
        estimate_hours(DONE, p(2, 0, 0), 7)
    with pytest.raises(ValueError):
        estimate_hours(DONE, p(2, 0, 0), 0)
    with pytest.raises(ValueError):
        loo_error(DONE, 6)


def test_loo_simple():
    done = [p(1.0, 0, 0, 2.0), p(2.0, 0, 0, 4.0), p(3.0, 0, 0, 6.0)]
    # each panel estimated from its nearest other panel
    assert loo_error(done, 1) == pytest.approx((2 + 2 + 2) / 3)


def test_left_out_panel_takes_no_part_in_scaling():
    done = [
        p(2.0, 0, 0, 3.0),
        p(3.0, 1, 0, 6.0),
        p(2.1, 1, 0, 5.0),
        p(10.0, 0, 0, 20.0),
    ]
    expected = 0.0
    for i, q in enumerate(done):
        rest = done[:i] + done[i + 1 :]
        lo = [min(r[f] for r in rest) for f in ("area", "openings")]
        sp = [
            max(r[f] for r in rest) - lo[j]
            for j, f in enumerate(("area", "openings"))
        ]

        def sc(x, lo=lo, sp=sp):
            return [
                (x[f] - lo[j]) / sp[j] if sp[j] else 0.0
                for j, f in enumerate(("area", "openings"))
            ]

        best = min(
            range(len(rest)),
            key=lambda j, rest=rest, q=q: math.dist(sc(rest[j]), sc(q)),
        )
        expected += abs(rest[best]["hours"] - q["hours"])
    assert loo_error(done, 1) == pytest.approx(expected / len(done))


def test_inputs_unchanged():
    done, new = copy.deepcopy(DONE), p(2.5, 1, 0)
    estimate_hours(done, new, 3)
    loo_error(done, 2)
    assert done == DONE and new == p(2.5, 1, 0)


def test_panel_outside_the_range():
    assert estimate_hours(DONE, p(5.0, 3, 1), 1) == 9.5


def test_fast_enough():
    rng = random.Random(19)
    done = [
        p(
            rng.uniform(1, 4),
            rng.randint(0, 3),
            rng.randint(0, 1),
            rng.uniform(2, 10),
        )
        for _ in range(400)
    ]
    start = time.perf_counter()
    assert loo_error(done, 5) >= 0
    assert time.perf_counter() - start < 3.0
