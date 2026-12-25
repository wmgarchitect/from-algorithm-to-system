"""Questions to ask an IFC schema itself, before asking a model.

IfcOpenShell carries the schemas IFC2X3, IFC4 and IFC4X3. These
functions read one: who an entity inherits from, what inherits from
it, and which entity declares each of its attributes.
"""

import ifcopenshell


def load(version):
    """The schema of a version: "IFC2X3", "IFC4" or "IFC4X3"."""
    return ifcopenshell.schema_by_name(version)


def ancestors(schema, name) -> list[str]:
    """The entity, its supertype, and so on up to the root."""
    chain, entity = [], schema.declaration_by_name(name)
    while entity is not None:
        chain.append(entity.name())
        entity = entity.supertype()
    return chain


def subtypes(schema, name) -> list[str]:
    """Every entity below this one, at any depth, sorted."""
    found = []
    for child in schema.declaration_by_name(name).subtypes():
        found.append(child.name())
        found.extend(subtypes(schema, child.name()))
    return sorted(found)


def is_kind(schema, name, parent) -> bool:
    """Is every `name` also a `parent`? IfcWallStandardCase is a
    kind of IfcWall; IfcCurtainWall is not."""
    wanted = schema.declaration_by_name(parent).name()
    return wanted in ancestors(schema, name)


def attribute_table(schema, name) -> list[tuple]:
    """(position, attribute, declared in, optional) for each
    attribute, in the order a file writes them."""
    rows = []
    for owner in reversed(ancestors(schema, name)):
        for a in schema.declaration_by_name(owner).attributes():
            rows.append((len(rows), a.name(), owner, a.optional()))
    return rows


def changes(old, new) -> tuple[list[str], list[str]]:
    """(entities only in new, entities only in old), sorted."""
    a = {e.name() for e in old.entities()}
    b = {e.name() for e in new.entities()}
    return sorted(b - a), sorted(a - b)
