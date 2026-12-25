"""Reading a Revit-shaped document. Everything here works on any
object that offers get, collect and elements with param: the
stand-in of this chapter, or the adapter around a real document."""

FOOT = 0.3048
FACTOR = {"length": FOOT, "area": FOOT**2, "volume": FOOT**3}


def find(doc, element, name):
    """(parameter, "instance" or "type"), looking on the element
    and then on its type; (None, None) when neither has it."""
    p = element.param(name)
    if p is not None:
        return p, "instance"
    kind = doc.get(element.type_id)
    if kind is not None and kind.param(name) is not None:
        return kind.param(name), "type"
    return None, None


def value(doc, element, name):
    """The parameter's value in Revit's own units, or None when
    the parameter does not exist or has no value."""
    p, _ = find(doc, element, name)
    if p is None or p.value is None:
        return None
    if p.storage == "ElementId" and p.value < 0:
        return None
    return p.value


def si(doc, element, name, kind):
    """A length, area or volume in metres, m2 or m3."""
    internal = value(doc, element, name)
    return None if internal is None else internal * FACTOR[kind]


def door_rows(doc) -> list[dict]:
    """The doors as an IFC-minded reader expects them."""
    rows = []
    for door in doc.collect("Doors"):
        level = doc.get(value(doc, door, "Level"))
        rows.append(
            {
                "mark": value(doc, door, "Mark"),
                "type": doc.get(door.type_id).name,
                "storey": level.name if level else None,
                "width": round(si(doc, door, "Width", "length"), 3),
                "rating": value(doc, door, "Fire Rating"),
                "closes": bool(value(doc, door, "Self Closing")),
            }
        )
    return sorted(rows, key=lambda r: r["mark"])
