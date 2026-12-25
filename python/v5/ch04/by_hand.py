"""Predict every line before you run it."""

import ifcopenshell.util.element as element

from clinic import build

m = build()
print(len(m.by_type("IfcDoor")), len(m.by_type("IfcDoorType")))
print(len(m.by_type("IfcWall")), len(m.by_type("IfcWallStandardCase")))
print(len(m.by_type("IfcSpatialStructureElement")))
d = next(d for d in m.by_type("IfcDoor") if d.Name == "D-11")
print(d.OverallWidth, d.Description, element.get_type(d).Name)
print(element.get_container(d).Name, d.is_a("IfcElement"), d.is_a())
print(len(m.get_inverse(d)), len(d.IsDefinedBy))
print(len([e for e in m.by_type("IfcElement") if element.get_type(e)]))
