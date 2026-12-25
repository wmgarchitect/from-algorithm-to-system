"""What the geometry engine returns: points and triangles."""

import ifcopenshell.util.placement
import ifcopenshell.util.unit

from clinic_geom import build
from measure import bbox, mesh

model = build()
room = next(
    s for s in model.by_type("IfcSpace") if s.Name == "Reception"
)

solid = room.Representation.Representations[0].Items[0]
print(
    solid.is_a(),
    "of depth",
    solid.Depth,
    "over a",
    solid.SweptArea.is_a(),
)
points, triangles = mesh(room)
print(len(points), "points,", len(triangles), "triangles")
print(
    "first triangle:",
    [tuple(round(c, 2) for c in points[i]) for i in triangles[0]],
)
low, high = bbox(points)
print(
    "box from",
    tuple(round(c, 2) for c in low),
    "to",
    tuple(round(c, 2) for c in high),
)

mm = ifcopenshell.util.unit.convert_file_length_units(
    model, "MILLIMETERS"
)
room_mm = next(
    s for s in mm.by_type("IfcSpace") if s.Name == "Reception"
)
matrix = ifcopenshell.util.placement.get_local_placement(
    room_mm.ObjectPlacement
)
print("the same room in a model in millimetres:")
print("  placement origin", tuple(float(v) for v in matrix[:3, 3]))
print(
    "  first mesh point",
    tuple(round(c, 2) for c in mesh(room_mm)[0][0]),
)
