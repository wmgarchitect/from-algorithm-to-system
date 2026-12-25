"""Where a property lives: the walk from a door to a fire rating."""

from clinic_data import build

model = build()
door = next(d for d in model.by_type("IfcDoor") if d.Name == "D-11")

for relation in door.IsDefinedBy:
    pset = relation.RelatingPropertyDefinition
    print("on the door:", pset.is_a(), pset.Name)
    for p in pset.HasProperties:
        value = p.NominalValue
        print("  ", p.Name, "=", repr(value.wrappedValue), value.is_a())

door_type = door.IsTypedBy[0].RelatingType
for pset in door_type.HasPropertySets:
    print("on its type:", pset.is_a(), pset.Name)
    for p in pset.HasProperties:
        value = p.NominalValue
        print("  ", p.Name, "=", repr(value.wrappedValue), value.is_a())
