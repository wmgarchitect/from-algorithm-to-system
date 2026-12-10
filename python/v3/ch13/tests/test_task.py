"""Acceptance tests for the chapter 3.13 task: levels and two faces."""

import ast
import copy
import inspect
import os
import random
import sys
from dataclasses import dataclass, field
from importlib import import_module
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


# ---- a stand-in for Autodesk.Revit.DB -------------------------------
@dataclass
class Doc:
    levels: list = field(default_factory=list)
    log: list = field(default_factory=list)
    open: bool = False
    fail_after: int = 10**9


@dataclass
class LevelObj:
    Elevation: float
    Name: str = ""


def make_db():
    class Level:
        @staticmethod
        def Create(doc, elevation):
            if not doc.open:
                raise RuntimeError("outside a transaction")
            if len(doc.levels) >= doc.fail_after:
                raise RuntimeError("host refused")
            lv = LevelObj(elevation)
            doc.levels.append(lv)
            return lv

    class FilteredElementCollector:
        def __init__(self, doc):
            self.doc = doc

        def OfClass(self, cls):
            return list(self.doc.levels)

    class Transaction:
        def __init__(self, doc, name):
            self.doc, self.name = doc, name

        def Start(self):
            self.doc.open = True
            self.saved = [(lv, lv.Elevation) for lv in self.doc.levels]
            self.doc.log.append(("start", self.name))

        def Commit(self):
            self.doc.open = False
            self.doc.log.append(("commit", self.name))

        def RollBack(self):
            for lv, elevation in self.saved:
                lv.Elevation = elevation
            self.doc.levels[:] = [lv for lv, _ in self.saved]
            self.doc.open = False
            self.doc.log.append(("rollback", self.name))

    return SimpleNamespace(
        Level=Level,
        FilteredElementCollector=FilteredElementCollector,
        Transaction=Transaction,
    )


RG = SimpleNamespace(
    Point3d=lambda x, y, z: ("pt", x, y, z),
    Vector3d=lambda x, y, z: ("vec", x, y, z),
    Plane=lambda origin, normal: ("plane", origin, normal),
)


def test_levels_default_names():
    assert task.levels([3.15, 3.15, 3.6]) == [
        ("L00", 0.0),
        ("L01", 3.15),
        ("L02", 6.3),
        ("L03", 9.9),
    ]


def test_levels_with_names_and_base():
    out = task.levels([4.5], names=["Ground", "First"], base=-1.2)
    assert out == [("Ground", -1.2), ("First", 3.3)]


def test_levels_refuses_bad_input():
    with pytest.raises(ValueError):
        task.levels([3.0, 0.0])
    with pytest.raises(ValueError):
        task.levels([3.0], names=["only one"])


def test_to_feet_is_exact():
    assert task.to_feet(3.048) == pytest.approx(10.0, abs=1e-12)
    assert task.to_feet(1.0) == pytest.approx(3.280839895, abs=1e-9)


def test_create_levels_in_an_empty_document():
    doc, DB = Doc(), make_db()
    done = task.create_levels(doc, task.levels([3.048, 3.048]), DB)
    assert done == {
        "created": ["L00", "L01", "L02"],
        "moved": [],
        "unchanged": [],
    }
    assert [lv.Name for lv in doc.levels] == ["L00", "L01", "L02"]
    assert [lv.Elevation for lv in doc.levels] == pytest.approx(
        [0.0, 10.0, 20.0], abs=1e-9
    )


def test_one_transaction():
    doc = Doc()
    task.create_levels(doc, task.levels([3.0, 3.0]), make_db())
    assert doc.log == [
        ("start", "Create levels"),
        ("commit", "Create levels"),
    ]


def test_existing_levels_are_moved_or_left_alone():
    doc, DB = Doc(), make_db()
    doc.levels = [
        LevelObj(0.0, "L00"),
        LevelObj(task.to_feet(3.0), "L01"),
        LevelObj(task.to_feet(6.5), "L02"),
    ]
    doc.levels[1].Elevation = 3.0 / 0.3048
    doc.levels[2].Elevation = 6.5 / 0.3048
    done = task.create_levels(doc, task.levels([3.0, 3.0, 3.0]), DB)
    assert done == {
        "created": ["L03"],
        "moved": ["L02"],
        "unchanged": ["L00", "L01"],
    }
    assert doc.levels[2].Elevation == pytest.approx(6.0 / 0.3048)


def test_a_failure_rolls_everything_back():
    doc, DB = Doc(fail_after=2), make_db()
    doc_levels_before = []
    with pytest.raises(RuntimeError):
        task.create_levels(doc, task.levels([3.0, 3.0, 3.0]), DB)
    assert doc.levels == doc_levels_before
    assert doc.log[-1] == ("rollback", "Create levels")


def test_gh_planes():
    planes = task.gh_planes([("L00", 0.0), ("L01", 3.15)], RG)
    assert planes == [
        ("plane", ("pt", 0, 0, 0.0), ("vec", 0, 0, 1)),
        ("plane", ("pt", 0, 0, 3150.0), ("vec", 0, 0, 1)),
    ]
    assert task.gh_planes([("L", 2.0)], RG, scale=1.0)[0][1][3] == 2.0


def test_the_core_imports_no_host():
    tree = ast.parse(inspect.getsource(task))
    top = [
        n
        for n in tree.body
        if isinstance(n, (ast.Import, ast.ImportFrom))
    ]
    names = [a.name for n in top for a in n.names] + [
        n.module or "" for n in top if isinstance(n, ast.ImportFrom)
    ]
    assert not any(
        x.split(".")[0] in ("Rhino", "Autodesk", "clr") for x in names
    )


def test_random_round_trips_through_feet():
    rng = random.Random(313)
    for _ in range(40):
        heights = [
            rng.randint(250, 600) / 100
            for _ in range(rng.randint(1, 30))
        ]
        wanted = task.levels(
            heights, base=rng.choice([0.0, -1.2, 0.45])
        )
        doc = Doc()
        task.create_levels(doc, wanted, make_db())
        back = [
            (lv.Name, round(lv.Elevation * 0.3048, 6))
            for lv in doc.levels
        ]
        assert back == wanted


def test_inputs_are_not_changed():
    heights = [3.0, 3.5]
    wanted = task.levels(heights)
    before = copy.deepcopy(wanted)
    task.create_levels(Doc(), wanted, make_db())
    task.gh_planes(wanted, RG)
    assert heights == [3.0, 3.5] and wanted == before
