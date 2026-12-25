"""Relationships are entities. The schema has six families of them."""

from collections import Counter

import ifcopenshell

from clinic_links import build

schema = ifcopenshell.schema_by_name("IFC4")


def below(entity):
    return sum(1 + below(child) for child in entity.subtypes())


for family in schema.declaration_by_name("IfcRelationship").subtypes():
    print(f"{family.name():18}{below(family) + 1:3} entities")

model = build()
used = Counter(r.is_a() for r in model.by_type("IfcRelationship"))
print()
for name, n in sorted(used.items()):
    print(f"{n:3} {name}")
print(
    f"{sum(used.values()):3} relationships for",
    len(model.by_type("IfcElement")),
    "elements",
)
