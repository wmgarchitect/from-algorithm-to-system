"""Acceptance tests for the chapter 3.10 task: an onion."""

import ast
import copy
import inspect
import os
import random
import sys
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))

ROOMS = [
    {"name": "Hall", "people": 220, "exits": ["D1", "D2"]},
    {"name": "Bar", "people": 60, "exits": ["D2"]},
    {"name": "Kitchen", "people": 12, "exits": ["D3", "D9"]},
]
DOORS = {"D1": 1200, "D2": 1100, "D3": 900}


def test_door_load():
    assert task.door_load(ROOMS, "D1") == 220
    assert task.door_load(ROOMS, "D2") == 280
    assert task.door_load(ROOMS, "D7") == 0


def test_required_width():
    assert task.required_width(0) == 850
    assert task.required_width(170) == 850
    assert task.required_width(171) == 900
    assert task.required_width(280) == 1400


def test_door_findings():
    assert task.door_findings(ROOMS, DOORS) == [
        "D2: 1100 mm, needs 1400 mm",
        "Kitchen: exit D9 not found",
    ]
    assert task.door_findings([], {}) == []


def test_the_centre_does_no_io():
    for fn in (task.door_load, task.required_width, task.door_findings):
        tree = ast.parse(inspect.getsource(fn))
        calls = {
            n.func.id
            for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
        }
        assert not calls & {"open", "print", "input"}, fn.__name__


def test_the_centre_does_not_change_its_input():
    rooms, doors = copy.deepcopy(ROOMS), dict(DOORS)
    task.door_findings(rooms, doors)
    assert rooms == ROOMS and doors == DOORS


def test_memory_rooms_filters_and_copies():
    data = [{**r, "level": "L1"} for r in ROOMS] + [
        {"name": "Roof", "people": 5, "exits": [], "level": "L9"}
    ]
    source = task.MemoryRooms(data)
    got = source.rooms("L1")
    assert got == ROOMS
    got[0]["people"] = 0
    assert source.rooms("L1")[0]["people"] == 220


def test_csv_doors(tmp_path):
    path = tmp_path / "doors.csv"
    path.write_text(
        "door,level,width\nD1,L1,1200\nD2,L1,1100\nD5,L2,950\n",
        encoding="utf-8",
    )
    assert task.CsvDoors(path).doors("L1") == {"D1": 1200, "D2": 1100}
    assert task.CsvDoors(path).doors("L3") == {}


def test_file_report(tmp_path):
    path = tmp_path / "out.txt"
    task.FileReport(path).write(["a", "b"])
    task.FileReport(path).write(["c"])
    assert path.read_text(encoding="utf-8") == "c\n"


class Doors:
    def __init__(self, doors):
        self.data = doors

    def doors(self, level):
        return dict(self.data)


def test_check_level_with_fakes_writes_once(capsys):
    calls = []

    class Spy:
        def write(self, lines):
            calls.append(list(lines))

    rooms = task.MemoryRooms([{**r, "level": "L1"} for r in ROOMS])
    n = task.check_level("L1", rooms, Doors(DOORS), Spy())
    assert n == 2
    assert calls == [
        [
            "L1: 2 findings",
            "D2: 1100 mm, needs 1400 mm",
            "Kitchen: exit D9 not found",
        ]
    ]
    assert capsys.readouterr().out == ""


def test_check_level_from_files(tmp_path):
    doors = tmp_path / "doors.csv"
    doors.write_text(
        "door,level,width\nD1,L1,1200\nD2,L1,1100\nD3,L1,900\n",
        encoding="utf-8",
    )
    out = tmp_path / "report.txt"
    rooms = task.MemoryRooms([{**r, "level": "L1"} for r in ROOMS])
    task.check_level(
        "L1", rooms, task.CsvDoors(doors), task.FileReport(out)
    )
    assert (
        out.read_text(encoding="utf-8").splitlines()[0]
        == "L1: 2 findings"
    )


def test_list_report_keeps_everything():
    report = task.ListReport()
    report.write(["a"])
    report.write(["b", "c"])
    assert report.lines == ["a", "b", "c"]


def test_random_levels_agree_with_a_direct_count(capsys):
    rng = random.Random(310)
    for _ in range(40):
        names = [f"D{i}" for i in range(rng.randint(1, 6))]
        doors = {
            d: rng.choice([800, 850, 900, 1000, 1200]) for d in names
        }
        rooms = [
            {
                "name": f"R{k}",
                "people": rng.randint(0, 200),
                "exits": rng.sample(names, rng.randint(1, len(names))),
                "level": "L1",
            }
            for k in range(rng.randint(0, 8))
        ]
        report = task.ListReport()
        n = task.check_level(
            "L1", task.MemoryRooms(rooms), Doors(doors), report
        )
        too_narrow = sum(
            doors[d]
            < max(
                850,
                -(
                    -sum(r["people"] for r in rooms if d in r["exits"])
                    * 5
                    // 50
                )
                * 50,
            )
            for d in doors
        )
        assert n == too_narrow == len(report.lines) - 1
    assert capsys.readouterr().out == ""
