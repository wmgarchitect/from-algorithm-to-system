"""A door fills an opening, and the opening voids a wall."""

from collections import Counter

from clinic_links import build
from relations import host

model = build()
door = next(d for d in model.by_type("IfcDoor") if d.Name == "D-06")

fill = door.FillsVoids[0]
opening = fill.RelatingOpeningElement
void = opening.VoidsElements[0]
wall = void.RelatingBuildingElement
print(
    door.Name,
    "->",
    fill.is_a(),
    "->",
    opening.Name,
    "->",
    void.is_a(),
    "->",
    wall.Name,
)
print("the same walk as a function:", host(door).Name)

per_wall = Counter(host(d).Name for d in model.by_type("IfcDoor"))
print(
    "walls with two doors:",
    " ".join(sorted(w for w, n in per_wall.items() if n == 2)),
)
empty = [
    o.Name
    for o in model.by_type("IfcOpeningElement")
    if not o.HasFillings
]
print("openings with nothing in them:", " ".join(empty))
window = model.by_type("IfcWindow")[0]
print("host of window", window.Name, "is", host(window))
