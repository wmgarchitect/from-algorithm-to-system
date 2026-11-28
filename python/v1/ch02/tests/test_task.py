"""Acceptance tests for the chapter 1.2 task. Do not change them."""
import copy

import pytest

from task import storey_height_issues

GOOD = [
    {"name": "L01", "elevation": 3200},
    {"name": "L02", "elevation": 6400},
    {"name": "L03", "elevation": 9600},
]


def test_heights_in_range_give_no_issues():
    assert storey_height_issues(GOOD) == []


def test_low_and_high_storeys_are_reported_in_order():
    storeys = [
        {"name": "L01", "elevation": 3200},
        {"name": "L02", "elevation": 5300},
        {"name": "L03", "elevation": 11800},
    ]
    assert storey_height_issues(storeys) == [
        "L01-L02: height 2100 mm below 2400",
        "L02-L03: height 6500 mm above 6000",
    ]


def test_ground_floor_at_zero_is_a_real_elevation():
    storeys = [
        {"name": "L00", "elevation": 0},
        {"name": "L01", "elevation": 7000},
    ]
    assert storey_height_issues(storeys) == [
        "L00-L01: height 7000 mm above 6000"]


def test_missing_elevation_is_reported_and_skipped():
    storeys = [
        {"name": "L00", "elevation": 0},
        {"name": "L01"},
        {"name": "L02", "elevation": 3000},
        {"name": "L03", "elevation": None},
    ]
    assert storey_height_issues(storeys) == [
        "L01: missing elevation",
        "L03: missing elevation",
    ]


def test_unsorted_input_is_sorted_by_elevation_and_not_changed():
    storeys = [GOOD[2], GOOD[0], GOOD[1]]
    before = copy.deepcopy(storeys)
    assert storey_height_issues(storeys) == []
    assert storeys == before


def test_limits_are_keyword_only():
    assert storey_height_issues(GOOD, min_height=3500) == [
        "L01-L02: height 3200 mm below 3500",
        "L02-L03: height 3200 mm below 3500",
    ]
    with pytest.raises(TypeError):
        storey_height_issues(GOOD, 3500)


def test_fewer_than_two_storeys_give_no_height_issues():
    assert storey_height_issues([]) == []
    single = [{"name": "L05", "elevation": 16000}]
    assert storey_height_issues(single) == []


def test_nothing_is_printed(capsys):
    storey_height_issues(GOOD + [{"name": "L09"}])
    assert capsys.readouterr().out == ""
