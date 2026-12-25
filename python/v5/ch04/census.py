"""A first look at a model: what is in it, where, and what is odd."""

from collections import Counter

import ifcopenshell.util.element as element


def census(model) -> dict:
    elements = model.by_type("IfcElement")
    storeys = Counter()
    for e in elements:
        container = element.get_container(e)
        storeys[container.Name if container else "(none)"] += 1
    return {
        "schema": model.schema,
        "application": model.header.file_name.originating_system,
        "instances": len(list(model)),
        "classes": Counter(e.is_a() for e in elements),
        "storeys": dict(storeys),
        "untyped": Counter(
            e.is_a() for e in elements if element.get_type(e) is None
        ),
        "proxies": sorted(
            e.Name or ""
            for e in model.by_type("IfcBuildingElementProxy")
        ),
        "unnamed": sum(1 for e in elements if not e.Name),
    }
