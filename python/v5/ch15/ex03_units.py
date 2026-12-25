"""Revit's own units: decimal feet, whatever the screen shows."""

from fake_revit import clinic_doc
from reading import si, value

doc = clinic_doc()
door = next(
    d for d in doc.collect("Doors") if d.param("Mark").value == "D-02"
)
lobby = next(r for r in doc.collect("Rooms") if r.name == "Lobby")
first = next(v for v in doc.collect("Levels") if v.name == "First")

rows = (
    (door, "Width", "length"),
    (door, "Height", "length"),
    (first, "Elevation", "length"),
    (lobby, "Area", "area"),
)
print(f"{'parameter':11}{'in Revit':>12}{'in SI':>10}")
for element, name, kind in rows:
    print(
        f"{name:11}{value(doc, element, name):12.5f}"
        f"{si(doc, element, name, kind):10.3f}"
    )
area = value(doc, lobby, "Area")
print(
    f"the lobby's area with the factor of a length: {area * 0.3048:.2f}"
)
