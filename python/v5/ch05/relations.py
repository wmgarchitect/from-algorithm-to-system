"""Walks along the relationships of an IFC model.

Each function goes backwards from an element to a relationship and
forwards to the other end, and returns None or an empty list when
the relationship is not there.
"""

import ifcopenshell.util.element as element


def container(e):
    """The spatial element e is contained in, directly."""
    for rel in getattr(e, "ContainedInStructure", ()):
        return rel.RelatingStructure
    return None


def whole(e):
    """The thing e is a part of: a storey for a space, a curtain
    wall for its plates."""
    for rel in getattr(e, "Decomposes", ()):
        return rel.RelatingObject
    return None


def parts(e) -> list:
    """The direct parts of e, sorted by name."""
    found = [p for rel in e.IsDecomposedBy for p in rel.RelatedObjects]
    return sorted(found, key=lambda p: p.Name or "")


def host(e):
    """The element whose opening e fills: the wall of a door."""
    for fill in getattr(e, "FillsVoids", ()):
        for void in fill.RelatingOpeningElement.VoidsElements:
            return void.RelatingBuildingElement
    return None


def parent(e):
    """The one thing directly above e: its container, else the whole
    it is part of, else the element it is hosted by or cut from."""
    if e.is_a("IfcOpeningElement"):
        return element.get_voided_element(e)
    return container(e) or whole(e) or host(e)


def path(e) -> list:
    """From the top of the model down to e."""
    chain = [e]
    while (above := parent(chain[-1])) is not None:
        chain.append(above)
    return chain[::-1]
