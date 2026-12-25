"""Area and volume from triangles, checked against the library."""

import ifcopenshell.geom
import ifcopenshell.util.shape

from clinic_geom import build
from measure import SETTINGS, floor_area, mesh, volume

model = build()
print(f"{'space':11}{'floor m2':>9}{'volume m3':>11}{'library':>16}")
for name in ("Reception", "Lobby", "WC"):
    room = next(s for s in model.by_type("IfcSpace") if s.Name == name)
    points, triangles = mesh(room)
    geometry = ifcopenshell.geom.create_shape(SETTINGS, room).geometry
    theirs = (
        ifcopenshell.util.shape.get_footprint_area(geometry),
        ifcopenshell.util.shape.get_volume(geometry),
    )
    print(
        f"{name:11}{floor_area(points, triangles):9.2f}"
        f"{volume(points, triangles):11.2f}"
        f"{theirs[0]:9.2f}{theirs[1]:7.2f}"
    )
