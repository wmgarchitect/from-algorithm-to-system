"""A second model, from another office: a small annex. Its lengths
are in millimetres and its areas in square metres, which is what
many authoring tools export."""

import ifcopenshell.api

from clinic import _new, _run
from clinic_data import _qto

# fmt: off
DOORS = {"A-01": 900.0, "A-02": 900.0, "A-03": 1000.0, "A-04": 1800.0}
AREAS = {"Waiting": 18.0, "Office": 11.5, "Plant": None}
# fmt: on


def build(length="MILLIMETERS", metric=True):
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = _new(model, "IfcProject", "Annex")
    _run(
        model,
        "unit.assign_unit",
        length={"is_metric": metric, "raw": length},
    )
    building = _new(model, "IfcBuilding", "Annex")
    storey = _new(model, "IfcBuildingStorey", "Annex Ground")
    _run(
        model,
        "aggregate.assign_object",
        products=[building],
        relating_object=project,
    )
    _run(
        model,
        "aggregate.assign_object",
        products=[storey],
        relating_object=building,
    )
    spaces = []
    for name, area in AREAS.items():
        space = _new(model, "IfcSpace", name)
        spaces.append(space)
        if area is not None:
            _qto(
                model,
                space,
                "Qto_SpaceBaseQuantities",
                {"NetFloorArea": area},
            )
    _run(
        model,
        "aggregate.assign_object",
        products=spaces,
        relating_object=storey,
    )
    doors = [
        _new(
            model,
            "IfcDoor",
            name,
            OverallHeight=2100.0,
            OverallWidth=width,
        )
        for name, width in DOORS.items()
    ]
    _run(
        model,
        "spatial.assign_container",
        products=doors,
        relating_structure=storey,
    )
    return model
