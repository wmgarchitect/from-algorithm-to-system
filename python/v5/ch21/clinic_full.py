"""The clinic of this volume in one file: the model as chapters 5.4
to 5.9 built it, with its property sets and quantities, its
placements and space solids, its doors in place, space boundaries,
exits, zones and classification codes, and with the faults those
chapters left in the data. build() returns the IfcOpenShell model.
Lengths are in metres."""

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


def build_base():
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


# --- chapter 5.6: properties and quantities

# fmt: off
AREAS = {
    "Lobby": 28.0, "Reception": 12.5, "Consult 1": 14.0,
    "Consult 2": 14.0, "WC": 4.5, "Stair G": 9.0, "Stair 1": 9.0,
    "Landing": 16.0, "Treatment": 22.0, "Staff": 12.0, "Store": 6.0,
}
# fmt: on


def _qto(model, product, name, quantities):
    qto = _run(model, "pset.add_qto", product=product, name=name)
    key = uuid.uuid5(NAMESPACE, f"{name}/{product.GlobalId}")
    qto.GlobalId = ifcopenshell.guid.compress(key.hex)
    _run(model, "pset.edit_qto", qto=qto, properties=quantities)


def build_data():
    model = build_base()
    for wall in model.by_type("IfcWall"):
        if wall.Name.startswith("EW"):
            common = {
                "IsExternal": True,
                "FireRating": "REI 60",
                "ThermalTransmittance": 0.25,
            }
        else:
            common = {"IsExternal": False}
            if wall.Name in ("PW-G4", "PW-14"):
                common["FireRating"] = "EI 60"
        _pset(model, wall, "Pset_WallCommon", common)
    for door in model.by_type("IfcDoor"):
        if door.Name in ("D-01", "D-14"):
            _pset(model, door, "Clinic_Door", {"Ironmongery": "Set B"})
    for space in model.by_type("IfcSpace"):
        _qto(
            model,
            space,
            "Qto_SpaceBaseQuantities",
            {"NetFloorArea": AREAS[space.Name]},
        )
    return model


# --- chapter 5.7: placements and solids

HEIGHT = 2.7
# fmt: off
ROOMS = {  # name: (x, y, width, depth) in the building's own frame
    "Lobby": (0.0, 0.0, 7.0, 4.0),
    "Reception": (7.0, 0.0, 5.0, 2.5),
    "WC": (7.0, 2.5, 3.0, 1.5),
    "Stair G": (12.0, 0.0, 3.0, 3.0),
    "Consult 1": (0.0, 4.0, 4.0, 3.5),
    "Consult 2": (4.0, 4.0, 4.0, 3.5),
    "Treatment": (2.5, 0.0, 5.5, 4.0),
    "Staff": (8.0, 4.0, 4.0, 3.0),
    "Store": (5.0, 4.0, 3.0, 2.0),
    "Landing": (8.0, 0.0, 4.0, 4.0),
    "Stair 1": (12.0, 0.0, 3.0, 3.0),
}
# fmt: on


def place(model, product, relative_to, at, x_axis=None):
    """Give a product a local placement: an origin, and optionally
    the direction of its x axis, in the frame of another placement."""
    axis = ref = None
    if x_axis is not None:
        axis = model.create_entity("IfcDirection", (0.0, 0.0, 1.0))
        ref = model.create_entity("IfcDirection", x_axis)
    origin = model.create_entity("IfcCartesianPoint", at)
    frame = model.create_entity(
        "IfcAxis2Placement3D", origin, axis, ref
    )
    product.ObjectPlacement = model.create_entity(
        "IfcLocalPlacement", relative_to, frame
    )
    return product.ObjectPlacement


def box(model, context, width, depth, height):
    """A rectangle with a corner at the origin, extruded upwards."""
    corners = [(0.0, 0.0), (width, 0.0), (width, depth), (0.0, depth)]
    points = [
        model.create_entity("IfcCartesianPoint", c)
        for c in corners + corners[:1]
    ]
    profile = model.create_entity(
        "IfcArbitraryClosedProfileDef",
        "AREA",
        None,
        model.create_entity("IfcPolyline", points),
    )
    up = model.create_entity("IfcDirection", (0.0, 0.0, 1.0))
    solid = model.create_entity(
        "IfcExtrudedAreaSolid", profile, None, up, height
    )
    return model.create_entity(
        "IfcShapeRepresentation", context, "Body", "SweptSolid", [solid]
    )


# --- chapter 5.8: doors in place, boundaries, exits, zones

# fmt: off
DOOR_AT = {  # mark: where it is in the building's frame, what it joins
    "D-01": ((3.5, 0.0),   ["Lobby"]),
    "D-02": ((7.0, 3.25),  ["Lobby", "WC"]),
    "D-03": ((2.0, 4.0),   ["Lobby", "Consult 1"]),
    "D-04": ((5.5, 4.0),   ["Lobby", "Consult 2"]),
    "D-05": ((7.0, 1.25),  ["Lobby", "Reception"]),
    "D-06": ((12.0, 1.25), ["Reception", "Stair G"]),
    "D-07": ((4.0, 5.75),  ["Consult 1", "Consult 2"]),
    "D-08": ((12.0, 1.5),  ["Landing", "Stair 1"]),
    "D-09": ((8.0, 2.0),   ["Treatment", "Landing"]),
    "D-10": ((10.0, 4.0),  ["Landing", "Staff"]),
    "D-11": ((6.5, 4.0),   ["Treatment", "Store"]),
    "D-12": ((9.0, 4.0),   []),
    "D-13": ((8.0, 5.0),   ["Staff", "Store"]),
    "D-14": ((10.0, 0.0),  ["Landing"]),
}
EXITS = ("D-01", "D-14")
ZONES = {
    "Public": ["Lobby", "Reception", "WC"],
    "Clinical": ["Consult 1", "Consult 2", "Treatment"],
    "Staff": ["Staff", "Store"],
    "Escape": ["Stair G", "Stair 1"],
}
# fmt: on


def bound(model, space, element, side="INTERNAL"):
    """One space boundary: this element bounds this space."""
    rel = _new(
        model, "IfcRelSpaceBoundary", f"{space.Name}/{element.Name}"
    )
    rel.RelatingSpace = space
    rel.RelatedBuildingElement = element
    rel.PhysicalOrVirtualBoundary = "PHYSICAL"
    rel.InternalOrExternalBoundary = side
    return rel


def build_spaces(rotated=True):
    model = build_data()
    top = _run(model, "context.add_context", context_type="Model")
    body = _run(
        model,
        "context.add_context",
        context_type="Model",
        context_identifier="Body",
        target_view="MODEL_VIEW",
        parent=top,
    )
    named = {e.Name: e for e in model.by_type("IfcProduct")}
    site = model.by_type("IfcSite")[0]
    building = model.by_type("IfcBuilding")[0]
    on_site = place(model, site, None, (0.0, 0.0, 0.0))
    turn = (0.8, 0.6, 0.0) if rotated else None
    in_site = place(model, building, on_site, (10.0, 5.0, 0.0), turn)

    for storey in model.by_type("IfcBuildingStorey"):
        level = place(
            model, storey, in_site, (0.0, 0.0, storey.Elevation)
        )
        for space in storey.IsDecomposedBy[0].RelatedObjects:
            x, y, width, depth = ROOMS[space.Name]
            place(model, space, level, (x, y, 0.0))
            space.Representation = model.create_entity(
                "IfcProductDefinitionShape",
                None,
                None,
                [box(model, body, width, depth, HEIGHT)],
            )
        for door in storey.ContainsElements[0].RelatedElements:
            if door.is_a("IfcDoor"):
                x, y = DOOR_AT[door.Name][0]
                place(model, door, level, (x, y, 0.0))

    for mark, (_, rooms) in DOOR_AT.items():
        side = "EXTERNAL" if len(rooms) == 1 else "INTERNAL"
        for room in rooms:
            bound(model, named[room], named[mark], side)
    for mark in EXITS:
        _pset(model, named[mark], "Pset_DoorCommon", {"FireExit": True})

    stair = named["ST-1"]
    place(model, stair, in_site, (13.5, 1.5, 0.0))
    _pset(
        model,
        stair,
        "Pset_StairCommon",
        {"NumberOfRiser": 20, "RiserHeight": 0.16, "TreadLength": 0.28},
    )
    for room in ("Stair G", "Stair 1"):
        bound(model, named[room], stair)

    for name, rooms in ZONES.items():
        zone = _new(model, "IfcZone", name)
        _run(
            model,
            "group.assign_group",
            products=[named[r] for r in rooms],
            group=zone,
        )
    return model


# --- chapter 5.9: classification

# fmt: off
EF = {
    "EF_25":       "Wall and barrier elements",
    "EF_25_10":    "Walls",
    "EF_25_10_25": "External walls",
    "EF_25_10_40": "Internal walls",
    "EF_25_30":    "Openings",
    "EF_25_30_25": "Doors",
    "EF_25_30_97": "Windows",
    "EF_30":       "Roofs, floor and paving elements",
    "EF_35":       "Stairs and ramps",
    "EF_35_10":    "Stairs",
    "EF_35_10_30": "External stairs",
    "EF_35_10_40": "Internal stairs",
}
# fmt: on

SYSTEM = "Uniclass 2015"


def build(rotated=True):
    model = build_spaces(rotated)
    system = _run(
        model,
        "classification.add_classification",
        classification=SYSTEM,
    )
    system.Source = "NBS"

    def tag(products, code, title=None):
        _run(
            model,
            "classification.add_reference",
            products=list(products),
            identification=code,
            name=title or EF.get(code),
            classification=system,
        )

    # doors: once, on each type
    tag(model.by_type("IfcDoorType"), "EF_25_30_25")
    # windows have no type: on each window, and two were missed
    windows = sorted(model.by_type("IfcWindow"), key=lambda w: w.Name)
    tag(windows[:-2], "EF_25_30_97")
    walls = {w.Name: w for w in model.by_type("IfcWall")}
    outer = [w for n, w in walls.items() if n.startswith("EW")]
    inner = [w for n, w in walls.items() if n.startswith("PW")]
    tag(outer, "EF_25_10_25")
    tag(inner[:-2], "EF_25_10_40")
    tag(inner[-2:-1], "EF_25_10")  # classified, but one level short
    tag(inner[-1:], "EF_25_10_4O", "Internal walls")  # a letter O
    tag(model.by_type("IfcSlab"), "EF_30")
    tag(model.by_type("IfcStair"), "EF_35_10_40")
    return model


if __name__ == "__main__":
    build().write("clinic.ifc")
