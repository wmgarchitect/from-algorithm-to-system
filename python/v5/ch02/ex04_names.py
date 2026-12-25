"""Positions get their names from the schema. IfcOpenShell knows the
schema; our reader only knows the text."""

from pathlib import Path

import ifcopenshell

from step import read

_, instances = read(Path("clinic.ifc").read_text())
door = instances[31]
schema = ifcopenshell.schema_by_name("IFC4")
entity = schema.declaration_by_name("IfcDoor")
for attribute, value in zip(entity.all_attributes(), door.args):
    if value is not None:
        print(f"{attribute.name():15} {value!r}")
print(
    "inverse:",
    ", ".join(
        a.name()
        for a in entity.all_inverse_attributes()
        if a.name()
        in ("IsTypedBy", "IsDefinedBy", "ContainedInStructure")
    ),
)

model = ifcopenshell.open("clinic.ifc")
same = all(
    model.by_id(i).is_a().upper() == inst.entity
    for i, inst in instances.items()
)
print(
    "instances:",
    len(instances),
    "by hand,",
    len(list(model)),
    "by IfcOpenShell; same entities:",
    same,
)
