"""A door's family, and who gave it each of its attributes."""

from schema_map import ancestors, attribute_table, load

s = load("IFC4")
print(" > ".join(ancestors(s, "IfcDoor")))
print()
for position, name, owner, optional in attribute_table(s, "IfcDoor"):
    print(
        f"{position:2} {name:25}{owner:15}"
        f"{'optional' if optional else 'required'}"
    )
print()
print(
    "the same question in capitals:",
    s.declaration_by_name("IFCDOOR").name(),
)
