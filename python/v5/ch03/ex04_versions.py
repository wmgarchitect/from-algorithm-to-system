"""What changed between versions of the schema."""

from schema_map import changes, load

V = ("IFC2X3", "IFC4", "IFC4X3")
schemas = [load(v) for v in V]
for old, new in zip(schemas, schemas[1:]):
    added, removed = changes(old, new)
    print(
        f"{old.name()} to {new.name()}: {len(added)} entities added,"
        f" {len(removed)} removed"
    )

print()
print(f"{'':24}" + "".join(f"{v:>8}" for v in V))
for name in (
    "IfcDoorStyle",
    "IfcDoorType",
    "IfcWallStandardCase",
    "IfcWallElementedCase",
    "IfcBuildingElement",
    "IfcBuiltElement",
    "IfcBridge",
    "IfcAlignment",
):
    row = ""
    for s in schemas:
        there = name in {e.name() for e in s.entities()}
        row += f"{'yes' if there else '-':>8}"
    print(f"{name:24}{row}")
