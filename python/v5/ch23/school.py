"""One wing of a fictional primary school, on two nights.

Rooms, doors, four beams and three ducts: what the nightly check
of this chapter needs and no more. Every figure is invented."""

import uuid
from pathlib import Path

import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid

NAMESPACE = uuid.UUID("2b8d6c1e-7a44-4f0b-8f3e-5d9c0a1b2c3d")
ROOMS = {  # name: (kind, area in m2, pupils or None)
    "Class 1": ("Classroom", 56.0, 30),
    "Class 2": ("Classroom", 56.0, 30),
    "Class 3": ("Classroom", 56.0, None),
    "Class 4": ("Classroom", 52.0, 30),
    "Hall": ("Hall", 120.0, None),
    "Corridor": ("Circulation", 67.2, None),
    "Staff": ("Office", 20.0, None),
    "WC": ("Sanitary", 12.0, None),
    "Store": ("Storage", 6.0, None),
    "Plant": ("Plant", 12.0, None),
}
FIRE = {"FireExit": False, "FireRating": "EI 30", "SelfClosing": False}
DOORS = {  # mark: (width, properties of Pset_DoorCommon)
    "D-01": (0.9, {"FireExit": False}),
    "D-02": (0.9, {"FireExit": False}),
    "D-03": (0.9, {"FireExit": False}),
    "D-04": (0.9, {"FireExit": False}),
    "D-05": (1.8, {"FireExit": True}),
    "D-06": (1.8, {"FireExit": True}),
    "D-07": (0.8, {}),
    "D-08": (0.9, {"FireExit": False}),
    "D-09": (1.0, {"FireExit": True}),
    "D-10": (1.0, {"FireExit": True}),
    "D-11": (0.9, {}),
    "D-12": (1.0, FIRE),
}
BEAM, DUCT = "IfcBeam", "IfcDuctSegment"
BOXES = {  # name: (class, corner x y z, size x y z)
    "B-1": (BEAM, (7.0, 0.0, 2.9), (0.3, 12.0, 0.5)),
    "B-2": (BEAM, (14.0, 0.0, 2.9), (0.3, 12.0, 0.5)),
    "B-3": (BEAM, (21.0, 0.0, 2.9), (0.3, 12.0, 0.5)),
    "B-4": (BEAM, (28.0, 0.0, 2.9), (0.3, 12.0, 0.5)),
    "DU-1": (DUCT, (0.0, 9.0, 2.4), (28.0, 0.6, 0.4)),
    "DU-2": (DUCT, (0.0, 10.0, 2.7), (13.0, 0.4, 0.3)),
    "DU-3": (DUCT, (15.0, 10.0, 2.4), (13.0, 0.4, 0.4)),
}


def _run(model, usecase, **settings):
    return ifcopenshell.api.run(usecase, model, **settings)


def _guid(key):
    return ifcopenshell.guid.compress(uuid.uuid5(NAMESPACE, key).hex)


def _new(model, ifc_class, name, **attributes):
    entity = _run(
        model, "root.create_entity", ifc_class=ifc_class, name=name
    )
    entity.GlobalId = _guid(f"{ifc_class}/{name}")
    for attribute, value in attributes.items():
        setattr(entity, attribute, value)
    return entity


def _pset(model, product, name, properties, quantities=False):
    kind = "qto" if quantities else "pset"
    pset = _run(model, f"pset.add_{kind}", product=product, name=name)
    pset.GlobalId = _guid(f"{name}/{product.GlobalId}")
    _run(
        model,
        f"pset.edit_{kind}",
        **{kind: pset},
        properties=properties,
    )


def _box(model, body, product, corner, size):
    w, d, h = size
    profile = model.create_entity(
        "IfcRectangleProfileDef",
        "AREA",
        None,
        model.create_entity(
            "IfcAxis2Placement2D",
            model.create_entity("IfcCartesianPoint", (w / 2, d / 2)),
        ),
        w,
        d,
    )
    solid = model.create_entity(
        "IfcExtrudedAreaSolid",
        profile,
        None,
        model.create_entity("IfcDirection", (0.0, 0.0, 1.0)),
        h,
    )
    shape = model.create_entity(
        "IfcShapeRepresentation", body, "Body", "SweptSolid", [solid]
    )
    product.Representation = model.create_entity(
        "IfcProductDefinitionShape", None, None, [shape]
    )
    product.ObjectPlacement = model.create_entity(
        "IfcLocalPlacement",
        None,
        model.create_entity(
            "IfcAxis2Placement3D",
            model.create_entity("IfcCartesianPoint", corner),
        ),
    )


def build(night=1):
    """The model as delivered on night 1, or on night 2 with eight
    changes made to it."""
    rooms, doors, boxes = dict(ROOMS), dict(DOORS), dict(BOXES)
    if night == 2:
        rooms["Class 3"] = ("Classroom", 56.0, 30)
        rooms["Library"] = ("Library", None, None)
        doors["D-12"] = (1.0, {**FIRE, "SelfClosing": True})
        doors["D-10"] = (0.9, {"FireExit": True})
        del doors["D-07"]
        boxes["DU-2"] = (DUCT, (0.0, 10.0, 2.4), (13.0, 0.4, 0.3))
        boxes["DU-3"] = (DUCT, (15.0, 10.0, 2.6), (13.0, 0.4, 0.4))
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = _new(model, "IfcProject", "Hillside Primary School")
    _run(
        model,
        "unit.assign_unit",
        length={"is_metric": True, "raw": "METERS"},
    )
    context = _run(model, "context.add_context", context_type="Model")
    body = _run(
        model,
        "context.add_context",
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=context,
    )
    site = _new(model, "IfcSite", "Site")
    building = _new(model, "IfcBuilding", "Teaching wing")
    storey = _new(model, "IfcBuildingStorey", "Ground", Elevation=0.0)
    for part, whole in (
        (site, project),
        (building, site),
        (storey, building),
    ):
        _run(
            model,
            "aggregate.assign_object",
            products=[part],
            relating_object=whole,
        )
    for name, (kind, area, pupils) in rooms.items():
        space = _new(model, "IfcSpace", name, ObjectType=kind)
        _run(
            model,
            "aggregate.assign_object",
            products=[space],
            relating_object=storey,
        )
        if area is not None:
            _pset(
                model,
                space,
                "Qto_SpaceBaseQuantities",
                {"NetFloorArea": area},
                quantities=True,
            )
        if pupils is not None:
            _pset(
                model,
                space,
                "Pset_SpaceOccupancyRequirements",
                {"OccupancyNumber": pupils},
            )
    things = []
    for mark, (width, common) in doors.items():
        door = _new(
            model,
            "IfcDoor",
            mark,
            OverallWidth=width,
            OverallHeight=2.1,
        )
        if common:
            _pset(model, door, "Pset_DoorCommon", common)
        things.append(door)
    for name, (ifc_class, corner, size) in boxes.items():
        thing = _new(model, ifc_class, name)
        _box(model, body, thing, corner, size)
        things.append(thing)
    _run(
        model,
        "spatial.assign_container",
        products=things,
        relating_structure=storey,
    )
    for n, rel in enumerate(model.by_type("IfcRelationship")):
        rel.GlobalId = _guid(f"relationship/{n}")
        for members in ("RelatedObjects", "RelatedElements"):
            if hasattr(rel, members):  # a set: give it one order
                ordered = sorted(
                    getattr(rel, members), key=lambda e: e.id()
                )
                setattr(rel, members, ordered)
    return model


def write(folder, night):
    """Write a night's model as a file whose bytes do not depend
    on when it was written. Returns the path."""
    model = build(night)
    model.header.file_name.time_stamp = f"2027-03-0{7 + night}T22:00:00"
    path = Path(folder) / f"school-night{night}.ifc"
    model.write(str(path))
    return path
