"""Class 2: the rule needs values the model does not state."""

from clinic_full import build
from rules import clear_width, minutes, patient_doors_wide

model = build()
for label in ("EI 30", "REI 60", "60", "FD30S", "fire", None):
    print(f"{str(label):8}{minutes(label)}")

by_width = {}
for door in model.by_type("IfcDoor"):
    width = clear_width(model, door)
    by_width.setdefault(round(width, 2), []).append(door.Name)
for width, names in sorted(by_width.items()):
    print(f"clear {width:.2f} m: {len(names)} doors")
for r in patient_doors_wide(model):
    if r.outcome == "fail":
        print(f"  {r.subject}: {r.note}")
