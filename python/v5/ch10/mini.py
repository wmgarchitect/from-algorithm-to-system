"""A requirement as plain data, and forty lines that evaluate it.

A specification is {"name", "applies": [facets], "requires":
[facets]}. A facet is a tuple:
    ("entity", "IFCDOOR")
    ("property", set name, property name)            it is stated
    ("property", set name, property name, value)     and has this value
"""

import ifcopenshell.util.element as element

MISSING = object()


def facet(e, f) -> str | None:
    """None when the element satisfies the facet, else the reason."""
    if f[0] == "entity":
        if e.is_a().upper() == f[1]:
            return None
        return f"is an {e.is_a()}"
    if f[0] == "property":
        psets = element.get_psets(e)
        value = psets.get(f[1], {}).get(f[2], MISSING)
        if value is MISSING or value is None:
            return f"{f[1]}.{f[2]} is not stated"
        if len(f) == 4 and value != f[3]:
            return f"{f[1]}.{f[2]} is {value!r}, not {f[3]!r}"
        return None
    raise ValueError(f"unknown facet {f[0]}")


def evaluate(model, spec) -> dict:
    """Sort every element of the model into one of three groups."""
    out = {"not applicable": [], "pass": [], "fail": []}
    for e in model.by_type("IfcElement"):
        if any(facet(e, f) for f in spec["applies"]):
            out["not applicable"].append(e.Name)
            continue
        reasons = [
            r for r in (facet(e, f) for f in spec["requires"]) if r
        ]
        if reasons:
            out["fail"].append((e.Name, "; ".join(reasons)))
        else:
            out["pass"].append(e.Name)
    return out
