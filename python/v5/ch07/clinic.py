"""The clinic of chapter 5.1 as a real IFC4 model, built in code.

Two storeys, 11 spaces, 18 walls, 14 doors of 4 types, 12 windows,
3 slabs, a stair and two things nobody classified. Lengths are in
metres. The model has no geometry yet; chapter 5.7 adds it. Every
GlobalId is derived from a name, so the model is the same on every
run.
"""

import uuid

import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid

# fmt: off
SPACES = {
    "Ground": ["Lobby", "Reception", "Consult 1", "Consult 2", "WC",
               "Stair G"],
    "First": ["Stair 1", "Landing", "Treatment", "Staff", "Store"],
}

# name: width, fire rating, self-closing
DOOR_TYPES = {
    "Single 900":  (0.9, None,    False),
    "Access 1000": (1.0, None,    False),
    "Fire 1000":   (1.0, "EI 30", True),
    "Double 1800": (1.8, None,    False),
}

# mark, type, storey, the door's own properties
DOORS = [
    ("D-01", "Double 1800", "Ground", {}),
    ("D-02", "Single 900",  "Ground", {}),
    ("D-03", "Access 1000", "Ground", {}),
    ("D-04", "Access 1000", "Ground", {}),
    ("D-05", "Access 1000", "Ground", {}),
    ("D-06", "Fire 1000",   "Ground", {"SelfClosing": False}),
    ("D-07", "Single 900",  "Ground", {}),
    ("D-08", "Fire 1000",   "First",  {}),
    ("D-09", "Access 1000", "First",  {}),
    ("D-10", "Single 900",  "First",  {}),
    ("D-11", "Fire 1000",   "First",  {"FireRating": "EI 60"}),
    ("D-12", "Single 900",  "First",  {}),
    ("D-13", "Single 900",  "First",  {}),
    ("D-14", "Double 1800", "First",  {}),
]
# fmt: on

NAMESPACE = uuid.UUID("6f0b5a1e-51c0-4d6e-9d57-0a1f3c5d2b11")


def _run(model, usecase, **settings):
    return ifcopenshell.api.run(usecase, model, **settings)


def _new(model, ifc_class, name, **attributes):
    """A rooted entity with a GlobalId that depends on its name."""
    entity = _run(
        model, "root.create_entity", ifc_class=ifc_class, name=name
    )
    key = uuid.uuid5(NAMESPACE, f"{ifc_class}/{name}")
    entity.GlobalId = ifcopenshell.guid.compress(key.hex)
    for attribute, value in attributes.items():
        setattr(entity, attribute, value)
    return entity


def _pset(model, product, name, properties):
    pset = _run(model, "pset.add_pset", product=product, name=name)
    key = uuid.uuid5(NAMESPACE, f"{name}/{product.GlobalId}")
    pset.GlobalId = ifcopenshell.guid.compress(key.hex)
    _run(model, "pset.edit_pset", pset=pset, properties=properties)


def build():
    model = ifcopenshell.api.run("project.create_file", version="IFC4")
    project = _new(model, "IfcProject", "Clinic")
    _run(
        model,
        "unit.assign_unit",
        length={"is_metric": True, "raw": "METERS"},
    )
    site = _new(model, "IfcSite", "Site")
    building = _new(model, "IfcBuilding", "Clinic")
    _run(
        model,
        "aggregate.assign_object",
        products=[site],
        relating_object=project,
    )
    _run(
        model,
        "aggregate.assign_object",
        products=[building],
        relating_object=site,
    )

    storeys = {}
    for n, name in enumerate(SPACES):
        storeys[name] = _new(
            model, "IfcBuildingStorey", name, Elevation=3.2 * n
        )
    _run(
        model,
        "aggregate.assign_object",
        products=list(storeys.values()),
        relating_object=building,
    )
    for storey, names in SPACES.items():
        spaces = [_new(model, "IfcSpace", s) for s in names]
        _run(
            model,
            "aggregate.assign_object",
            products=spaces,
            relating_object=storeys[storey],
        )

    def place(elements, storey):
        _run(
            model,
            "spatial.assign_container",
            products=elements,
            relating_structure=storeys[storey],
        )

    for s, storey in enumerate(SPACES):
        level = "G" if s == 0 else "1"
        place(
            [
                _new(
                    model,
                    "IfcWall",
                    f"EW-{level}{i}",
                    PredefinedType="SOLIDWALL",
                )
                for i in range(1, 5)
            ]
            + [
                _new(
                    model,
                    "IfcWallStandardCase",
                    f"PW-{level}{i}",
                    PredefinedType="PARTITIONING",
                )
                for i in range(1, 6)
            ]
            + [
                _new(model, "IfcWindow", f"W-{level}{i}")
                for i in range(1, 7)
            ]
            + [
                _new(
                    model,
                    "IfcSlab",
                    f"S-{level}",
                    PredefinedType="FLOOR",
                )
            ],
            storey,
        )
    place(
        [_new(model, "IfcSlab", "S-R", PredefinedType="ROOF")], "First"
    )
    place([_new(model, "IfcStair", "ST-1")], "Ground")
    place(
        [
            _new(model, "IfcBuildingElementProxy", "Object 12"),
            _new(model, "IfcBuildingElementProxy", "Object 13"),
        ],
        "Ground",
    )

    types = {}
    for name, (width, rating, closer) in DOOR_TYPES.items():
        types[name] = _new(
            model,
            "IfcDoorType",
            name,
            PredefinedType="DOOR",
            OperationType="SINGLE_SWING_LEFT",
        )
        common = {"SelfClosing": closer}
        if rating:
            common["FireRating"] = rating
        _pset(model, types[name], "Pset_DoorCommon", common)
    for mark, type_name, storey, own in DOORS:
        door = _new(
            model,
            "IfcDoor",
            mark,
            OverallHeight=2.1,
            OverallWidth=DOOR_TYPES[type_name][0],
        )
        _run(
            model,
            "type.assign_type",
            related_objects=[door],
            relating_type=types[type_name],
        )
        place([door], storey)
        if own:
            _pset(model, door, "Pset_DoorCommon", own)
    return model


if __name__ == "__main__":
    build().write("clinic.ifc")
