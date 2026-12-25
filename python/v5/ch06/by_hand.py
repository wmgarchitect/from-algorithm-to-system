"""Predict every line before you run it."""

import ifcopenshell.util.element as element

import annex
import clinic_data
from units import scale

c, a = clinic_data.build(), annex.build()
door = {d.Name: d for d in c.by_type("IfcDoor")}
common = "Pset_DoorCommon"
print(
    element.get_pset(door["D-11"], common, "FireRating"),
    element.get_pset(door["D-08"], common, "FireRating"),
    element.get_pset(door["D-03"], common, "FireRating"),
)
print(
    element.get_pset(door["D-06"], common, "SelfClosing"),
    len(door["D-06"].IsDefinedBy),
    len(door["D-08"].IsDefinedBy),
)
print(scale(c), scale(a), scale(a, "AREAUNIT"))
wide = a.by_type("IfcDoor")[3]
print(wide.OverallWidth, wide.OverallWidth * scale(a))
print(round(wide.OverallWidth * wide.OverallHeight * scale(a) ** 2, 2))
print(
    len(element.get_psets(door["D-01"])),
    len(element.get_psets(door["D-01"], should_inherit=False)),
)
