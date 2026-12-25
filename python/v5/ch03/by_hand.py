"""Predict every line before you run it."""

from schema_map import ancestors, attribute_table, is_kind, load
from site_model import build

s = load("IFC4")
print(len(ancestors(s, "IfcDoor")), ancestors(s, "IfcDoor")[-1])
print(
    is_kind(s, "IfcDoor", "IfcElement"),
    is_kind(s, "IfcElement", "IfcDoor"),
)
print(
    is_kind(s, "IfcCurtainWall", "IfcWall"),
    is_kind(s, "IfcWall", "IfcWall"),
)
table = attribute_table(s, "IfcDoor")
print(table[0][1:3], table[7][1:3], len(table))

m = build()
print(len(m.by_type("IfcWall")), len(m.by_type("IfcWallStandardCase")))
print(
    sum(1 for e in m if e.is_a() == "IfcWall"),
    sum(1 for e in m if e.is_a("IfcWall")),
)
print(len(m.by_type("IfcElement")), len(m.by_type("IfcDoorType")))
