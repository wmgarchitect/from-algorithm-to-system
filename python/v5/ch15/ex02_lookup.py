"""Instance or type: where a parameter is, and what an IFC export
would have to do about it."""

from fake_revit import clinic_doc
from reading import find, value

doc = clinic_doc()
doors = {d.param("Mark").value: d for d in doc.collect("Doors")}
for name in (
    "Mark",
    "Width",
    "Fire Rating",
    "Self Closing",
    "Acoustic",
):
    _, where = find(doc, doors["D-06"], name)
    print(
        f"{name:14}{str(where):10}{value(doc, doors['D-06'], name)!r}"
    )
print(doors["D-06"].param("Width"))
for mark in ("D-08", "D-11"):
    kind = doc.get(doors[mark].type_id)
    print(
        mark,
        "is a",
        repr(kind.name),
        "rated",
        value(doc, doors[mark], "Fire Rating"),
    )
