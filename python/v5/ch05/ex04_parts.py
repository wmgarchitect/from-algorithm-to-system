"""Contained in a storey, or part of something that is."""

import ifcopenshell.util.element as element

from clinic_links import build
from relations import container, parent, path, whole

model = build()
named = {e.Name: e for e in model.by_type("IfcProduct")}
plate = named["CW-1/P2"]

print("plate, direct container:", container(plate))
print("plate, part of:", whole(plate).Name)
print(
    "plate, container found by the library:",
    element.get_container(plate).Name,
)
print(" > ".join(e.Name for e in path(plate)))
print(" > ".join(e.Name for e in path(named["D-06"])))
print(" > ".join(e.Name for e in path(named["ST-1"])))

ground = named["Ground"]
direct = [
    e for e in model.by_type("IfcElement") if container(e) == ground
]
anywhere = [e for e in model.by_type("IfcElement") if ground in path(e)]
print("on Ground, contained directly:", len(direct))
print("on Ground, by any route:", len(anywhere))
print(
    "of which openings:",
    sum(1 for e in anywhere if e.is_a("IfcOpeningElement")),
)
print("Object 13 has a parent:", parent(named["Object 13"]) is not None)
