"""How a code is attached: the walk from a door to 'Doors'."""

from clinic_class import build
from classify import references

model = build()
door = next(d for d in model.by_type("IfcDoor") if d.Name == "D-08")
door_type = door.IsTypedBy[0].RelatingType

print("on the door itself:", len(door.HasAssociations), "associations")
for rel in door_type.HasAssociations:
    ref = rel.RelatingClassification
    system = ref.ReferencedSource
    print("on its type:", rel.is_a())
    print("  ->", ref.is_a(), ref.Identification, repr(ref.Name))
    print(
        "  ->", system.is_a(), repr(system.Name), "from", system.Source
    )
print(references(door))
wall = next(w for w in model.by_type("IfcWall") if w.Name == "EW-G1")
print(references(wall))
print(
    len(model.by_type("IfcClassificationReference")),
    "references,",
    len(model.by_type("IfcRelAssociatesClassification")),
    "associations",
)
