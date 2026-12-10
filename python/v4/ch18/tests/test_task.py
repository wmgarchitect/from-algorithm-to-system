"""Acceptance tests for the chapter 4.18 task: tagging rooms."""

import copy
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))


class PortError(Exception):
    """What a real document raises when an operation fails."""


class FakeDoc:
    """A document that records what was done to it."""

    def __init__(self, rooms, k=1.0, fail_on=None):
        self._rooms, self.k, self.fail_on = rooms, k, fail_on
        self.dots = {}  # tag id -> (room id, text, point)
        self.log, self.undo_open, self.redraw = [], None, True
        self.records, self.next_id = 0, 0

    def rooms(self):
        return self._rooms

    def metres_per_unit(self):
        return self.k

    def tags(self):
        return {room: tag for tag, (room, _, _) in self.dots.items()}

    def _change(self, what):
        assert self.undo_open, f"{what} outside an undo record"
        assert not self.redraw, f"{what} with redraw on"
        self.log.append(what)

    def add_tag(self, room_id, text, point):
        if room_id == self.fail_on:
            raise PortError("cannot add a dot here")
        self._change("add")
        self.next_id += 1
        tag = f"t{self.next_id}"
        self.dots[tag] = (room_id, text, point)
        return tag

    def delete(self, tag_id):
        self._change("delete")
        del self.dots[tag_id]

    def begin_undo(self, name):
        assert self.undo_open is None, "undo record already open"
        self.undo_open, self.records = name, self.records + 1
        return self.records

    def end_undo(self, record):
        assert record == self.records
        self.undo_open = None

    def set_redraw(self, on):
        self.redraw = on


def box(rid, name, x, y, w, d, z=0.0):
    return {
        "id": rid,
        "name": name,
        "points": [
            (x, y, z),
            (x + w, y, z),
            (x + w, y + d, z),
            (x, y + d, z),
        ],
    }


def texts(doc):
    return sorted(text for _, text, _ in doc.dots.values())


def test_one_room():
    doc = FakeDoc([box("a", "Kitchen", 0, 0, 4, 3)])
    report = task.tag_rooms(doc)
    assert report == {"tagged": 1, "skipped": [], "deleted": 0}
    ((room, text, point),) = doc.dots.values()
    assert room == "a" and text == "Kitchen\n12.0 m²"
    assert point == pytest.approx((2.0, 1.5, 0.0))


def test_millimetres():
    doc = FakeDoc([box("a", "Kitchen", 0, 0, 4000, 3000)], k=0.001)
    task.tag_rooms(doc)
    assert texts(doc) == ["Kitchen\n12.0 m²"]


def test_dot_at_area_centroid_and_room_level():
    studio = {
        "id": "s",
        "name": "Studio",
        "points": [
            (0, 0, 3.2),
            (6, 0, 3.2),
            (6, 2, 3.2),
            (2, 2, 3.2),
            (2, 5, 3.2),
            (0, 5, 3.2),
        ],
    }
    doc = FakeDoc([studio])
    task.tag_rooms(doc)
    ((_, text, point),) = doc.dots.values()
    assert text == "Studio\n18.0 m²"
    assert point == pytest.approx((7 / 3, 11 / 6, 3.2))


def test_running_twice_leaves_one_dot_per_room():
    doc = FakeDoc(
        [
            box("a", "Kitchen", 0, 0, 4, 3),
            box("b", "Living", 4, 0, 6, 5),
        ]
    )
    task.tag_rooms(doc)
    report = task.tag_rooms(doc)
    assert report["deleted"] == 2 and report["tagged"] == 2
    assert texts(doc) == ["Kitchen\n12.0 m²", "Living\n30.0 m²"]


def test_tags_of_removed_rooms_are_deleted():
    doc = FakeDoc(
        [
            box("a", "Kitchen", 0, 0, 4, 3),
            box("b", "Living", 4, 0, 6, 5),
        ]
    )
    task.tag_rooms(doc)
    doc._rooms = doc._rooms[:1]
    task.tag_rooms(doc)
    assert texts(doc) == ["Kitchen\n12.0 m²"]


def test_small_and_degenerate_rooms_skipped():
    rooms = [
        box("a", "Kitchen", 0, 0, 4, 3),
        box("b", "Duct", 10, 0, 0.5, 0.5),
        {"id": "c", "name": "Line", "points": [(0, 0, 0), (1, 0, 0)]},
        box("d", "Flat", 20, 0, 3, 0),
    ]
    doc = FakeDoc(rooms)
    report = task.tag_rooms(doc)
    assert report["tagged"] == 1
    assert sorted(report["skipped"]) == ["Duct", "Flat", "Line"]
    assert task.tag_rooms(FakeDoc(rooms), min_area=0.2)["tagged"] == 2


def test_one_undo_record_with_redraw_off():
    doc = FakeDoc(
        [
            box("a", "Kitchen", 0, 0, 4, 3),
            box("b", "Living", 4, 0, 6, 5),
        ]
    )
    task.tag_rooms(doc)
    task.tag_rooms(doc)
    assert doc.records == 2
    assert doc.undo_open is None and doc.redraw is True
    assert doc.log == ["add", "add", "delete", "delete", "add", "add"]


def test_undo_record_closed_when_the_port_fails():
    doc = FakeDoc(
        [
            box("a", "Kitchen", 0, 0, 4, 3),
            box("b", "Living", 4, 0, 6, 5),
        ],
        fail_on="b",
    )
    with pytest.raises(PortError):
        task.tag_rooms(doc)
    assert doc.undo_open is None


def test_redraw_restored_when_the_port_fails():
    doc = FakeDoc([box("a", "Kitchen", 0, 0, 4, 3)], fail_on="a")
    with pytest.raises(PortError):
        task.tag_rooms(doc)
    assert doc.redraw is True


def test_unnamed_and_clockwise_rooms():
    cw = {
        "id": "a",
        "name": "",
        "points": [(0, 0, 0), (0, 2, 0), (5, 2, 0), (5, 0, 0)],
    }
    doc = FakeDoc([cw])
    task.tag_rooms(doc)
    ((_, text, point),) = doc.dots.values()
    assert text == "(unnamed)\n10.0 m²"
    assert point == pytest.approx((2.5, 1.0, 0.0))


def test_far_from_the_origin():
    doc = FakeDoc(
        [box("a", "Kitchen", 500000e3, 4000000e3, 4000, 3000)], k=0.001
    )
    task.tag_rooms(doc)
    ((_, text, point),) = doc.dots.values()
    assert text == "Kitchen\n12.0 m²"
    assert point[0] == pytest.approx(500000e3 + 2000, abs=1e-3)


def test_bad_min_area_and_inputs_unchanged():
    rooms = [box("a", "Kitchen", 0, 0, 4, 3)]
    before = copy.deepcopy(rooms)
    doc = FakeDoc(rooms)
    with pytest.raises(ValueError):
        task.tag_rooms(doc, min_area=-1)
    assert doc.records == 0 and doc.dots == {}
    task.tag_rooms(doc)
    assert rooms == before
