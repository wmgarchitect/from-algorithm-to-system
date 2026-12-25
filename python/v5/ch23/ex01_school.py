"""The school, written to a file and read back."""

import tempfile
from collections import Counter

import ifcopenshell

from school import write

with tempfile.TemporaryDirectory() as folder:
    path = write(folder, night=1)
    size = path.stat().st_size
    model = ifcopenshell.open(str(path))
print(path.name, "is about", round(size / 1000), "kB")
print(
    model.by_type("IfcProject")[0].Name,
    "/",
    model.by_type("IfcBuilding")[0].Name,
)
count = Counter(e.is_a() for e in model.by_type("IfcProduct"))
for ifc_class in ("IfcSpace", "IfcDoor", "IfcBeam", "IfcDuctSegment"):
    print(f"{ifc_class:16}{count[ifc_class]:3}")
