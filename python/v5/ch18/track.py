"""Two ways to put the design into the document, both simple and
both wrong in a way worth seeing. The chapter task is the third."""

from fins import to_revit

CATEGORY = "Walls"


def made(doc):
    """The elements this tool created, oldest first."""
    return sorted(doc.collect(CATEGORY), key=lambda e: e.id)


def sync_naive(doc, design):
    """Create every fin, every time."""
    with doc.transaction("Fins"):
        for fin in design:
            doc.create(CATEGORY, "Fin", **to_revit(fin))
    return {"created": len(design), "updated": 0, "deleted": 0}


def sync_by_index(doc, design):
    """Remember by position: the first element made is the first
    fin, the second the second. Update those, create what is
    missing, delete what is left over."""
    old = made(doc)
    report = {"created": 0, "updated": 0, "deleted": 0}
    with doc.transaction("Fins"):
        for element, fin in zip(old, design):
            for name, value in to_revit(fin).items():
                if abs(element.param(name).value - value) > 1e-9:
                    doc.set(element.id, name, value)
                    report["updated"] += 1
                    break
        for fin in design[len(old) :]:
            doc.create(CATEGORY, "Fin", **to_revit(fin))
            report["created"] += 1
        for element in old[len(design) :]:
            doc.delete(element.id)
            report["deleted"] += 1
    return report
