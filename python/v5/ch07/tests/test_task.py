"""Acceptance tests for the chapter 5.7 task: world positions from
the chain of local placements."""

import os
import sys
from importlib import import_module
from pathlib import Path

import ifcopenshell.util.placement
import ifcopenshell.util.unit
import pytest

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import clinic_geom  # noqa: E402

task = import_module(os.environ.get("TASK_MODULE", "task"))


@pytest.fixture(scope="module")
def turned():
    return clinic_geom.build()


@pytest.fixture(scope="module")
def square():
    return clinic_geom.build(rotated=False)


@pytest.fixture
def fresh():
    return clinic_geom.build()


def named(model, name):
    return next(
        e for e in model.by_type("IfcProduct") if e.Name == name
    )


def test_origin_in_a_model_that_is_not_turned(square):
    assert task.origin(square, named(square, "Reception")) == (
        pytest.approx((17.0, 5.0, 0.0))
    )
    assert task.origin(square, named(square, "Staff")) == (
        pytest.approx((18.0, 9.0, 3.2))
    )


def test_the_site_and_an_element_without_a_placement(turned):
    assert task.origin(turned, named(turned, "Site")) == (
        pytest.approx((0.0, 0.0, 0.0))
    )
    assert task.origin(turned, named(turned, "D-01")) is None


def test_origin_at_the_buildings_own_origin(turned):
    assert task.origin(turned, named(turned, "Lobby")) == (
        pytest.approx((10.0, 5.0, 0.0))
    )
    assert task.origin(turned, named(turned, "Ground")) == (
        pytest.approx((10.0, 5.0, 0.0))
    )


def test_origin_in_a_turned_building(turned):
    assert task.origin(turned, named(turned, "Reception")) == (
        pytest.approx((15.6, 9.2, 0.0))
    )
    assert task.origin(turned, named(turned, "Consult 2")) == (
        pytest.approx((10.8, 10.6, 0.0))
    )


def test_origin_on_the_first_storey(turned):
    assert task.origin(turned, named(turned, "Landing")) == (
        pytest.approx((16.4, 9.8, 3.2))
    )


def test_a_local_point_in_the_world(turned):
    room = named(turned, "Reception")
    assert task.to_world(turned, room, (5.0, 2.5, 2.7)) == (
        pytest.approx((18.1, 14.2, 2.7))
    )
    assert task.to_world(turned, room, (0.0, 0.0, 0.0)) == (
        pytest.approx(task.origin(turned, room))
    )


def test_agrees_with_the_library_for_every_space(turned):
    for space in turned.by_type("IfcSpace"):
        matrix = ifcopenshell.util.placement.get_local_placement(
            space.ObjectPlacement
        )
        assert task.origin(turned, space) == pytest.approx(
            tuple(matrix[:3, 3])
        ), space.Name


def test_distance(turned):
    lobby = named(turned, "Lobby")
    assert task.distance(turned, lobby, named(turned, "Reception")) == (
        pytest.approx(7.0)
    )
    assert task.distance(turned, lobby, named(turned, "Stair 1")) == (
        pytest.approx(12.4193, abs=1e-4)
    )
    assert task.distance(turned, lobby, lobby) == 0.0


def test_metres_from_a_model_in_millimetres(turned):
    mm = ifcopenshell.util.unit.convert_file_length_units(
        turned, "MILLIMETERS"
    )
    assert task.origin(mm, named(mm, "Landing")) == (
        pytest.approx((16.4, 9.8, 3.2))
    )
    assert task.to_world(
        mm, named(mm, "Lobby"), (0.0, 0.0, 2700.0)
    ) == (pytest.approx((10.0, 5.0, 2.7)))
    assert task.off_level(mm) == ["Store"]


def test_one_space_is_off_its_level(turned, square):
    assert task.off_level(turned) == ["Store"]
    assert task.off_level(square) == ["Store"]


def test_corrected_none_is(fresh):
    store, staff = named(fresh, "Store"), named(fresh, "Staff")
    store.ObjectPlacement.PlacementRelTo = (
        staff.ObjectPlacement.PlacementRelTo
    )
    assert task.off_level(fresh) == []


def test_tolerance(fresh):
    store, staff = named(fresh, "Store"), named(fresh, "Staff")
    store.ObjectPlacement.PlacementRelTo = (
        staff.ObjectPlacement.PlacementRelTo
    )
    point = staff.ObjectPlacement.RelativePlacement.Location
    point.Coordinates = (8.0, 4.0, 0.005)
    assert task.off_level(fresh) == []
    assert task.off_level(fresh, tol=0.001) == ["Staff"]
    point.Coordinates = (8.0, 4.0, -0.5)
    assert task.off_level(fresh) == ["Staff"]
