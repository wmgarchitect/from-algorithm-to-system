"""One area schedule from several models, in square metres."""

import ifcopenshell.util.element as element

from units import scale


def space_rows(name, model) -> list[tuple]:
    """(model, space, net area in m2 or None) for every space."""
    factor = scale(model, "AREAUNIT")
    rows = []
    for space in model.by_type("IfcSpace"):
        area = element.get_pset(
            space, "Qto_SpaceBaseQuantities", "NetFloorArea"
        )
        rows.append(
            (name, space.Name, None if area is None else area * factor)
        )
    return sorted(rows)


def door_leaf_area(model) -> float:
    """Total width times height of all doors, in m2. Two lengths
    are multiplied, so the length scale applies twice."""
    factor = scale(model) ** 2
    return sum(
        d.OverallWidth * d.OverallHeight * factor
        for d in model.by_type("IfcDoor")
    )
