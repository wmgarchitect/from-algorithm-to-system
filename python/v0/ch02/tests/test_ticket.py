"""Acceptance tests for ticket 0.2, written before any code."""

import importlib
import os

import pytest

stair = importlib.import_module(os.environ.get("STAIR_MODULE", "stair"))
stair_flights = stair.stair_flights


@pytest.mark.parametrize("height", [2.60, 3.00, 3.10, 3.20, 4.50, 6.00])
def test_no_riser_is_higher_than_the_limit(height):
    flights = stair_flights(height)
    assert height / sum(flights) <= 0.180


def test_a_storey_that_fits_one_flight_has_one_flight():
    assert stair_flights(2.80) == [16]


def test_flights_are_balanced_not_filled():
    assert stair_flights(3.20) == [9, 9]


def test_larger_flights_come_first():
    assert stair_flights(6.00) == [12, 11, 11]


def test_the_limits_can_be_changed():
    assert stair_flights(3.00, max_riser=0.150, max_per_flight=12) == [
        10,
        10,
    ]


def test_a_height_that_is_not_positive_is_refused():
    with pytest.raises(ValueError):
        stair_flights(0)
