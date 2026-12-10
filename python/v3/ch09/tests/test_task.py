"""Acceptance tests for the chapter 3.9 task: a room schedule loader."""

import os
import random
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


def test_a_plain_comma_file():
    text = "Name,Number,Area\nLiving,1.01,28.0\nKitchen,1.02,11.5\n"
    assert task.load_schedule(text) == [
        {"name": "Living", "area": 28.0},
        {"name": "Kitchen", "area": 11.5},
    ]


def test_column_order_and_extra_columns_do_not_matter():
    text = "Level,Area (m2),Number,Room Name\n1,28.0,1.01,Living\n"
    assert task.load_schedule(text) == [
        {"name": "Living", "area": 28.0}
    ]


def test_semicolon_file_with_decimal_commas():
    text = "Raum;Space;Net Area\nx;Living;28,5\ny;Hall;1.250,75\n"
    assert task.load_schedule(text) == [
        {"name": "Living", "area": 28.5},
        {"name": "Hall", "area": 1250.75},
    ]


def test_tab_file_with_spaces_in_numbers():
    text = "ROOM\tAREA M2\nAtrium\t1 204,5\n"
    assert task.load_schedule(text) == [
        {"name": "Atrium", "area": 1204.5}
    ]


def test_quoted_thousands_in_a_comma_file():
    text = 'Name,Area\n"Hall, east","1,250"\n"Hall, west","1,250.5"\n'
    assert task.load_schedule(text) == [
        {"name": "Hall, east", "area": 1250.0},
        {"name": "Hall, west", "area": 1250.5},
    ]


def test_square_feet_are_converted():
    text = "Room,Area (sq ft)\nOffice,215.3\n"
    assert task.load_schedule(text) == [
        {"name": "Office", "area": 20.0}
    ]


def test_bom_blank_lines_and_spaces():
    text = "﻿  name , AREA \n\n Store , 4.5 \n\n"
    assert task.load_schedule(text) == [{"name": "Store", "area": 4.5}]


def test_empty_area_and_empty_name():
    text = "Name,Area\nBath,\n,12.0\nStudy,9.5\n"
    rooms = task.load_schedule(text)
    assert rooms == [
        {"name": "Bath", "area": None},
        {"name": "Study", "area": 9.5},
    ]
    assert task.unmeasured(rooms) == ["Bath"]
    assert task.total_area(rooms) == 9.5


def test_missing_columns_are_named():
    with pytest.raises(ValueError, match="area"):
        task.load_schedule("Name,Number\nLiving,1.01\n")
    with pytest.raises(ValueError, match="name"):
        task.load_schedule("Number,Area\n1.01,28\n")


def test_total_area_rounds():
    rooms = [{"name": "a", "area": 0.1}, {"name": "b", "area": 0.2}]
    assert task.total_area(rooms) == 0.3
    assert task.total_area([]) == 0


def write(rows, delim, decimal_comma, header):
    out = [delim.join(header)]
    for name, area in rows:
        text = "" if area is None else f"{area:,.2f}"
        if decimal_comma:
            text = text.replace(",", " ").replace(".", ",")
        elif "," in text:
            text = f'"{text}"'
        out.append(delim.join([name, text]))
    return "\n".join(out)


def test_random_schedules_round_trip():
    rng = random.Random(39)
    for _ in range(60):
        rows = [
            (
                f"R{i}",
                None
                if rng.random() < 0.1
                else rng.randint(1, 300000) / 100,
            )
            for i in range(rng.randint(1, 15))
        ]
        delim = rng.choice([",", ";", "\t"])
        header = [
            rng.choice(["Name", "room"]),
            rng.choice(["Area", "net area"]),
        ]
        text = write(rows, delim, delim != ",", header)
        got = task.load_schedule(text)
        assert [(r["name"], r["area"]) for r in got] == rows


def test_the_interface_is_three_functions():
    public = [
        n
        for n in dir(task)
        if callable(getattr(task, n))
        and not n.startswith("_")
        and getattr(getattr(task, n), "__module__", "") == task.__name__
    ]
    assert sorted(public) == [
        "load_schedule",
        "total_area",
        "unmeasured",
    ]
