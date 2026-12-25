"""Predict every line before you run it."""

from fake_revit import FOOT, clinic_doc
from reading import find, si, value

doc = clinic_doc()
doors = {d.param("Mark").value: d for d in doc.collect("Doors")}
print(len(doc.collect("Doors", types=True)), doors["D-11"].type_id > 0)
print(
    find(doc, doors["D-01"], "Width")[1], doors["D-01"].param("Width")
)
print(
    round(value(doc, doors["D-01"], "Width"), 2),
    round(si(doc, doors["D-01"], "Width", "length"), 2),
)
print(
    value(doc, doors["D-06"], "Self Closing"),
    value(doc, doors["D-03"], "Fire Rating"),
)
print(round(1 / FOOT, 4), round(10 * FOOT**2, 3))
level = doc.get(value(doc, doors["D-09"], "Level"))
print(level.name, round(si(doc, level, "Elevation", "length"), 1))
