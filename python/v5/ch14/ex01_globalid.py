"""A GlobalId is a GUID in a shorter alphabet."""

import uuid

import ifcopenshell.guid

from clinic_full import NAMESPACE, build
from globalid import CHARS, compress, expand

door = next(d for d in build().by_type("IfcDoor") if d.Name == "D-06")
print(door.GlobalId, len(door.GlobalId), "characters of", len(CHARS))
print(expand(door.GlobalId))
print(uuid.uuid5(NAMESPACE, "IfcDoor/D-06"))
library = ifcopenshell.guid.expand(door.GlobalId)
print(
    "same as the library:",
    library == expand(door.GlobalId).replace("-", ""),
)
print("and back:", compress(expand(door.GlobalId)) == door.GlobalId)
print(
    "first characters in use:",
    "".join(
        sorted({compress(str(uuid.uuid4()))[0] for _ in range(200)})
    ),
)
