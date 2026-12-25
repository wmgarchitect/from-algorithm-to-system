"""Predict every line before you run it."""

from clinic_geom import build
from measure import bbox, floor_area, mesh, volume
from placement import apply, chain, world

m = build()
room = {s.Name: s for s in m.by_type("IfcSpace")}
print(len(chain(room["WC"].ObjectPlacement)))
at = world(room["WC"].ObjectPlacement)
print(tuple(round(v, 1) for v in apply(at, (0.0, 0.0, 0.0))))
print(tuple(round(v, 1) for v in apply(at, (5.0, 0.0, 0.0))))
points, triangles = mesh(room["Stair 1"])
print(len(points), len(triangles), round(bbox(points)[0][2], 1))
print(
    round(floor_area(points, triangles), 1),
    round(volume(points, triangles), 1),
)
names = [
    link.PlacesObject[0].Name
    for link in chain(room["Store"].ObjectPlacement)
]
print(names[-2], round(bbox(mesh(room["Store"])[0])[1][2], 1))
