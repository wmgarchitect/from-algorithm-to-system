"""Acceptance tests for the chapter 1.12 task. Do not change them."""

import copy
import logging

from task import summarize_levels

ROOMS = [
    {"number": "101", "level": "L01", "area": "21.0"},
    {"number": "102", "level": "L01", "area": "9.5"},
    {"number": "103", "level": "l01 ", "area": "14.4"},
    {"number": "201", "level": "L02", "area": "32.25"},
]


def test_totals_per_level():
    result = summarize_levels(ROOMS)
    assert result["L01"]["rooms"] == 3
    assert result["L01"]["area_m2"] == 44.9
    assert result["L02"] == {"rooms": 1, "area_m2": 32.25,
                             "largest": "201"}


def test_level_names_are_tidied():
    assert sorted(summarize_levels(ROOMS)) == ["L01", "L02"]


def test_largest_room_compares_areas_as_numbers():
    assert summarize_levels(ROOMS)["L01"]["largest"] == "101"


def test_separate_calls_give_separate_results():
    first = summarize_levels(ROOMS[:1])
    second = summarize_levels(ROOMS[3:])
    assert list(first) == ["L01"]
    assert list(second) == ["L02"]
    assert first["L01"]["rooms"] == 1


def test_unreadable_area_is_skipped_with_a_warning(caplog):
    rooms = ROOMS + [{"number": "202", "level": "L02", "area": "n/a"}]
    with caplog.at_level(logging.WARNING, logger="task"):
        result = summarize_levels(rooms)
    assert result["L02"]["rooms"] == 1
    assert [r.getMessage() for r in caplog.records] == [
        "room 202: unreadable area 'n/a', skipped"
    ]


def test_input_is_not_changed():
    rooms = copy.deepcopy(ROOMS)
    summarize_levels(rooms)
    assert rooms == ROOMS


def test_empty_input():
    assert summarize_levels([]) == {}
