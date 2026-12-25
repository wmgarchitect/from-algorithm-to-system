"""Open a file and ask it what it is."""

import tempfile
from pathlib import Path

import ifcopenshell

from clinic import build

path = Path(tempfile.mkdtemp()) / "clinic.ifc"
build().write(str(path))

model = ifcopenshell.open(str(path))
print("schema:", model.schema)
print("written by:", model.header.file_name.originating_system[:12])
print("instances:", len(list(model)))
print("with a GlobalId:", len(model.by_type("IfcRoot")))

project = model.by_type("IfcProject")[0]
print("project:", project.Name, " id in this file:", project.id())
same = model.by_guid(project.GlobalId)
print("found again by GlobalId:", same == project)
print("found again by id:", model.by_id(project.id()) == project)
