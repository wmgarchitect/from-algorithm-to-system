"""Acceptance tests for the chapter 4.17 task: room areas."""

import math
import os
import sys
from importlib import import_module
from pathlib import Path

import pytest
import rhino3dm as r3

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
task = import_module(os.environ.get("TASK_MODULE", "task"))
from model import add_layer, add_outline, new_model  # noqa: E402

SCALE = {"m": 1.0, "mm": 1000.0, "cm": 100.0, "ft": 1 / 0.3048}


def house(folder, units="m", name="house.3dm", origin=(0.0, 0.0)):
    """Kitchen 4 x 3 m and living room 6 x 5 m on Level 1, a bedroom
    4 x 4 m on Level 2, furniture on its own layer, all drawn in
    the given units."""
    k, (ox, oy) = SCALE[units], origin

    def box(x, y, w, d):
        return [
            ((ox + x) * k, (oy + y) * k),
            ((ox + x + w) * k, (oy + y) * k),
            ((ox + x + w) * k, (oy + y + d) * k),
            ((ox + x) * k, (oy + y + d) * k),
        ]

    model = new_model(units)
    one = add_layer(model, "Level 1::Rooms")
    two = add_layer(model, "Level 2::Rooms")
    furn = add_layer(model, "Level 1::Furniture")
    add_outline(model, one, "Kitchen", box(0, 0, 4, 3), use="cook")
    add_outline(model, one, "Living", box(4, 0, 6, 5), use="live")
    add_outline(model, two, "Bedroom", box(0, 0, 4, 4), use="sleep")
    add_outline(model, furn, "Table", box(1, 1, 2, 1))
    path = Path(folder) / name
    assert model.Write(str(path), 8)
    return path


EXPECTED = [
    ("Level 1::Rooms", "Kitchen", 12.0),
    ("Level 1::Rooms", "Living", 30.0),
    ("Level 2::Rooms", "Bedroom", 16.0),
]


def same(found, expected, tol=1e-6):
    assert [(a, b) for a, b, _ in found] == [
        (a, b) for a, b, _ in expected
    ]
    for (_, _, x), (_, _, y) in zip(found, expected):
        assert x == pytest.approx(y, abs=tol)


def test_metres_per_unit():
    assert task.metres_per_unit("Meters") == 1.0
    assert task.metres_per_unit("Millimeters") == 0.001
    assert task.metres_per_unit("Centimeters") == 0.01
    assert task.metres_per_unit("Feet") == pytest.approx(0.3048)
    assert task.metres_per_unit("Inches") == pytest.approx(0.0254)


def test_unknown_units_raise():
    for name in ("None", "Unset", "CustomUnits", "Parsecs", ""):
        with pytest.raises(ValueError):
            task.metres_per_unit(name)


def test_rooms_in_metres(tmp_path):
    same(task.room_areas(house(tmp_path, "m")), EXPECTED)


def test_rooms_in_millimetres(tmp_path):
    same(task.room_areas(house(tmp_path, "mm")), EXPECTED)


def test_rooms_in_feet_and_centimetres(tmp_path):
    same(task.room_areas(house(tmp_path, "ft", "a.3dm")), EXPECTED)
    same(task.room_areas(house(tmp_path, "cm", "b.3dm")), EXPECTED)


def test_only_rooms_layers(tmp_path):
    names = [n for _, n, _ in task.room_areas(house(tmp_path))]
    assert "Table" not in names and len(names) == 3


def test_open_and_curved_skipped(tmp_path):
    path = house(tmp_path)
    model = r3.File3dm.Read(str(path))
    rooms = [
        lay.Index
        for lay in model.Layers
        if lay.FullPath == "Level 1::Rooms"
    ][0]
    attrs = r3.ObjectAttributes()
    attrs.LayerIndex = rooms
    attrs.Name = "Open"
    model.Objects.AddPolyline(
        [r3.Point3d(0, 0, 0), r3.Point3d(5, 0, 0), r3.Point3d(5, 5, 0)],
        attrs,
    )
    attrs.Name = "Circle"
    model.Objects.AddCircle(r3.Circle(r3.Point3d(20, 0, 0), 2.0), attrs)
    model.Write(str(path), 8)
    same(task.room_areas(path), EXPECTED)


def test_clockwise_room_is_positive(tmp_path):
    model = new_model("m")
    lay = add_layer(model, "Rooms")
    add_outline(model, lay, "Hall", [(0, 0), (0, 2), (5, 2), (5, 0)])
    path = tmp_path / "cw.3dm"
    model.Write(str(path), 8)
    same(task.room_areas(path), [("Rooms", "Hall", 10.0)])


def test_l_shaped_room(tmp_path):
    model = new_model("mm")
    lay = add_layer(model, "Rooms")
    corners = [
        (0, 0),
        (6000, 0),
        (6000, 2000),
        (2000, 2000),
        (2000, 5000),
        (0, 5000),
    ]
    add_outline(model, lay, "Studio", corners)
    path = tmp_path / "l.3dm"
    model.Write(str(path), 8)
    same(task.room_areas(path), [("Rooms", "Studio", 18.0)])


def test_area_by_use(tmp_path):
    path = house(tmp_path, "mm")
    model = r3.File3dm.Read(str(path))
    lay = [
        x.Index for x in model.Layers if x.FullPath == "Level 2::Rooms"
    ][0]
    add_outline(
        model,
        lay,
        "Store",
        [(0, 0), (2000, 0), (2000, 1000), (0, 1000)],
    )
    model.Write(str(path), 8)
    got = task.area_by_use(path)
    want = {
        "cook": 12.0,
        "live": 30.0,
        "sleep": 16.0,
        "unassigned": 2.0,
    }
    assert set(got) == set(want)
    for key in want:
        assert got[key] == pytest.approx(want[key], abs=1e-6)


def test_far_from_the_origin(tmp_path):
    path = house(tmp_path, "mm", origin=(500000.0, 4000000.0))
    found = task.room_areas(path)
    for (_, _, x), (_, _, y) in zip(found, EXPECTED):
        assert math.isclose(x, y, abs_tol=1e-4)


def test_missing_or_broken_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        task.room_areas(tmp_path / "nothing.3dm")
    bad = tmp_path / "bad.3dm"
    bad.write_bytes(b"not a rhino file")
    with pytest.raises(FileNotFoundError):
        task.room_areas(bad)
    before = house(tmp_path).read_bytes()
    task.room_areas(tmp_path / "house.3dm")
    assert (tmp_path / "house.3dm").read_bytes() == before
