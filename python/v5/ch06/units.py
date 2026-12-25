"""What a number in a model means: the units a file declares."""

import ifcopenshell.util.unit as unit


def declared(model) -> dict[str, str]:
    """{kind of unit: its name as the file declares it}."""
    out = {}
    for u in model.by_type("IfcUnitAssignment")[0].Units:
        if u.is_a("IfcNamedUnit"):
            out[u.UnitType] = unit.get_full_unit_name(u)
    return out


def scale(model, kind="LENGTHUNIT") -> float:
    """How many SI units one unit of the model is worth: 0.001 for
    a model in millimetres, 1.0 for areas in square metres."""
    return unit.calculate_unit_scale(model, kind)
