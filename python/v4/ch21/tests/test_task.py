"""Acceptance tests for the chapter 4.21 task: the sun's position.

Reference positions are from NREL's Solar Position Algorithm (as
implemented in pvlib), geometric altitude, without refraction.
"""

import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

ISTANBUL = (41.0082, 28.9784, 3)
SYDNEY = (-33.8688, 151.2093, 10)
QUITO = (-0.1807, -78.4678, -5)
REYKJAVIK = (64.1466, -21.9426, 0)
TOL = 0.05


def check(place, date, cases):
    for hour, alt, az in cases:
        a, z = task.sun_position(*place, *date, hour)
        assert a == pytest.approx(alt, abs=TOL), (date, hour)
        assert (z - az + 180) % 360 - 180 == pytest.approx(0, abs=TOL)


def test_julian_day_reference_dates():
    assert task.julian_day(2000, 1, 1, 12) == 2451545.0
    assert task.julian_day(1987, 1, 27) == 2446822.5
    assert task.julian_day(1957, 10, 4, 0.81 * 24) == pytest.approx(
        2436116.31
    )


def test_julian_day_months_and_leap_years():
    assert (
        task.julian_day(2024, 3, 1) - task.julian_day(2024, 2, 29) == 1
    )
    assert (
        task.julian_day(2026, 3, 1) - task.julian_day(2026, 2, 28) == 1
    )
    assert (
        task.julian_day(2026, 1, 1) - task.julian_day(2025, 12, 31) == 1
    )
    assert task.julian_day(2026, 6, 1, -6) == task.julian_day(
        2026, 5, 31, 18
    )


def test_declination_and_equation_of_time():
    equinox = task.julian_day(2026, 3, 20, 14 + 46 / 60)
    assert task.declination(equinox) == pytest.approx(0, abs=0.01)
    solstice = task.julian_day(2026, 6, 21, 8 + 24 / 60)
    assert task.declination(solstice) == pytest.approx(23.436, abs=0.01)
    nov = task.equation_of_time(task.julian_day(2026, 11, 3, 9))
    feb = task.equation_of_time(task.julian_day(2027, 2, 12, 3))
    assert nov == pytest.approx(16.49, abs=0.05)
    assert feb == pytest.approx(-14.22, abs=0.05)


def test_istanbul_in_april():
    check(
        ISTANBUL,
        (2026, 4, 15),
        [
            (16.0, 40.360, 243.868),
            (17.0, 29.727, 256.458),
            (18.0, 18.545, 267.075),
        ],
    )


def test_istanbul_in_november():
    check(
        ISTANBUL,
        (2026, 11, 3),
        [
            (9.0, 13.129, 123.829),
            (12.5, 33.723, 174.880),
            (15.0, 26.022, 215.905),
        ],
    )


def test_sydney_in_february():
    check(
        SYDNEY,
        (2027, 2, 12),
        [
            (8.0, 30.514, 86.528),
            (13.0, 66.876, 327.181),
            (18.5, 3.417, 255.754),
        ],
    )


def test_near_the_equator():
    check(
        QUITO,
        (2026, 9, 1),
        [
            (8.0, 26.214, 80.816),
            (9.0, 40.992, 79.033),
            (10.0, 55.634, 75.234),
        ],
    )


def test_far_north_in_winter():
    check(
        REYKJAVIK,
        (2026, 12, 25),
        [
            (10.5, -4.102, 139.883),
            (11.0, -2.143, 146.489),
            (12.0, 0.801, 159.929),
        ],
    )


def test_local_night_is_the_previous_utc_day():
    check(
        ISTANBUL,
        (2026, 6, 13),
        [
            (1.0, -25.794, 358.969),
            (2.5, -22.767, 21.415),
            (4.0, -13.923, 41.118),
        ],
    )


def test_sun_due_south_at_solar_noon():
    lat, lon, tz = ISTANBUL
    eot = task.equation_of_time(task.julian_day(2026, 11, 3, 9))
    noon = 12 + (60 * tz - 4 * lon - eot) / 60
    _, az = task.sun_position(lat, lon, tz, 2026, 11, 3, noon)
    assert az == pytest.approx(180, abs=0.05)


def test_ranges_and_polar_night_and_day():
    tromso = (69.6492, 18.9553, 1)
    alt, az = task.sun_position(*tromso, 2026, 12, 21, 12)
    assert alt < 0 and 0 <= az < 360
    alt, _ = task.sun_position(*tromso, 2026, 6, 21, 0.5)
    assert alt > 0
    for hour in range(24):
        _, az = task.sun_position(*ISTANBUL, 2026, 3, 1, hour)
        assert 0 <= az < 360


def test_bad_input():
    for args in (
        (91, 0, 0, 2026, 6, 1, 12),
        (0, 181, 0, 2026, 6, 1, 12),
        (0, 0, 0, 2026, 13, 1, 12),
        (0, 0, 0, 1800, 6, 1, 12),
        (0, 0, 0, 2026, 6, 0, 12),
    ):
        with pytest.raises(ValueError):
            task.sun_position(*args)
