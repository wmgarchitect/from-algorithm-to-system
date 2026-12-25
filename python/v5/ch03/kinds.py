"""What kind of thing is this element? Class, then predefined type."""

from collections import Counter

import ifcopenshell.util.element


def kind(element) -> tuple[str, str]:
    """(class, kind within the class). The kind is the predefined
    type; the element's ObjectType when that is USERDEFINED; and
    "-" when the class has none or it was left undefined."""
    predefined = ifcopenshell.util.element.get_predefined_type(element)
    if predefined in (None, "NOTDEFINED"):
        predefined = "-"
    return element.is_a(), predefined


def kind_table(model, parent) -> list[tuple]:
    """(class, kind, count) for every element under a parent class,
    sorted."""
    counts = Counter(kind(e) for e in model.by_type(parent))
    return sorted((c, k, n) for (c, k), n in counts.items())
