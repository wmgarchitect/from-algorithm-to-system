"""The clinic with what a route needs: every space and door in its
place, space boundaries for the doors and the stair, two exits and
four zones. Lengths are in metres."""

from clinic import _new, _pset, _run
from clinic_data import build as build_data
from clinic_geom import HEIGHT, ROOMS, box, place

# fmt: off
DOORS = {  # mark: where it is in the building's frame, what it joins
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


def build(rotated=True):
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
            if space.Name == "Treatment":
                # as declared: the fault of chapter 5.7 is corrected
                x, width = 2.5, 5.5
            place(model, space, level, (x, y, 0.0))
            space.Representation = model.create_entity(
                "IfcProductDefinitionShape",
                None,
                None,
                [box(model, body, width, depth, HEIGHT)],
            )
        for door in storey.ContainsElements[0].RelatedElements:
            if door.is_a("IfcDoor"):
                x, y = DOORS[door.Name][0]
                place(model, door, level, (x, y, 0.0))

    for mark, (_, rooms) in DOORS.items():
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
