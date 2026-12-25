"""The standard's own list of what a property set may hold."""

from collections import Counter

import ifcopenshell.util.pset

from clinic_data import build

library = ifcopenshell.util.pset.PsetQto("IFC4")
templates = library.templates[0].by_type("IfcPropertySetTemplate")
kinds = Counter(t.Name.split("_")[0] for t in templates)
print(len(templates), "templates:", dict(kinds))
print(
    "for a door:",
    ", ".join(sorted(library.get_applicable_names("IfcDoor"))[:4]),
    "...",
)

template = library.get_by_name("Pset_DoorCommon")
allowed = {
    p.Name: p.PrimaryMeasureType for p in template.HasPropertyTemplates
}
print(
    "Pset_DoorCommon:",
    len(allowed),
    "properties, among them",
    allowed["FireRating"],
    "FireRating and",
    allowed["SelfClosing"],
    "SelfClosing",
)

model = build()
for name, count in sorted(
    Counter(p.Name for p in model.by_type("IfcPropertySet")).items()
):
    template = library.get_by_name(name)
    if template is None:
        print(f"{name:17}{count:3}  not in the standard")
        continue
    known = {p.Name for p in template.HasPropertyTemplates}
    used = {
        p.Name
        for s in model.by_type("IfcPropertySet")
        if s.Name == name
        for p in s.HasProperties
    }
    print(
        f"{name:17}{count:3}  standard, uses {len(used)} of "
        f"{len(known)}, unknown: {sorted(used - known) or 'none'}"
    )
