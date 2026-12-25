"""The clinic of chapter 5.6 with placements for the spatial
structure and a solid for every space. Lengths are in metres."""

from clinic import _run
from clinic_data import build as build_data

HEIGHT = 2.7
# fmt: off
ROOMS = {  # name: (x, y, width, depth) in the building's own frame
    "Lobby": (0.0, 0.0, 7.0, 4.0),
    "Reception": (7.0, 0.0, 5.0, 2.5),
    "WC": (7.0, 2.5, 3.0, 1.5),
    "Stair G": (12.0, 0.0, 3.0, 3.0),
    "Consult 1": (0.0, 4.0, 4.0, 3.5),
    "Consult 2": (4.0, 4.0, 4.0, 3.5),
    "Treatment": (0.0, 0.0, 6.0, 4.0),
    "Staff": (0.0, 4.0, 4.0, 3.0),
    "Store": (4.0, 4.0, 3.0, 2.0),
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
    site = model.by_type("IfcSite")[0]
    building = model.by_type("IfcBuilding")[0]
    on_site = place(model, site, None, (0.0, 0.0, 0.0))
    turn = (0.8, 0.6, 0.0) if rotated else None
    in_site = place(model, building, on_site, (10.0, 5.0, 0.0), turn)
    levels = {}
    for storey in model.by_type("IfcBuildingStorey"):
        levels[storey.Name] = place(
            model, storey, in_site, (0.0, 0.0, storey.Elevation)
        )
    for storey in model.by_type("IfcBuildingStorey"):
        for space in storey.IsDecomposedBy[0].RelatedObjects:
            x, y, width, depth = ROOMS[space.Name]
            # the store was copied from the ground storey and still
            # hangs on that storey's placement
            level = "Ground" if space.Name == "Store" else storey.Name
            place(model, space, levels[level], (x, y, 0.0))
            shape = model.create_entity(
                "IfcProductDefinitionShape",
                None,
                None,
                [box(model, body, width, depth, HEIGHT)],
            )
            space.Representation = shape
    return model
