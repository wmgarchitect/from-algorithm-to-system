"""An instance is an object. Its attributes have the schema's names."""

from clinic import build

model = build()
door = next(d for d in model.by_type("IfcDoor") if d.Name == "D-06")

print(door)
print(door.is_a(), door.Name, door.OverallWidth, door.Tag)
filled = {k: v for k, v in door.get_info().items() if v is not None}
print(filled)

relation = door.IsTypedBy[0]
print(relation.is_a(), "->", relation.RelatingType.Name)
print(
    "the type's occurrences:",
    " ".join(sorted(d.Name for d in relation.RelatedObjects)),
)

try:
    door.FireRating
except AttributeError as error:
    print("AttributeError:", str(error).split("has ")[1])
