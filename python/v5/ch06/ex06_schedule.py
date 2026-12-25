"""An area schedule from two models, one in millimetres."""

import annex
import clinic_data
from schedule import door_leaf_area, space_rows
from units import scale

models = {"clinic": clinic_data.build(), "annex": annex.build()}

rows = [r for name, m in models.items() for r in space_rows(name, m)]
for name, space, area in rows:
    shown = "no quantity" if area is None else f"{area:6.1f}"
    print(f"{name:8}{space:11}{shown}")
total = sum(area for _, _, area in rows if area is not None)
missing = sum(1 for _, _, area in rows if area is None)
print(
    f"net floor area {total:.1f} m2, {missing} space without a quantity"
)

print()
widths = [
    d.OverallWidth
    for m in models.values()
    for d in m.by_type("IfcDoor")
]
print(f"door widths added as they are: {sum(widths):.1f}")
metres = sum(
    d.OverallWidth * scale(m)
    for m in models.values()
    for d in m.by_type("IfcDoor")
)
print(f"door widths in metres: {metres:.1f}")
leaf = sum(door_leaf_area(m) for m in models.values())
print(f"door leaf area: {leaf:.2f} m2")
wrong = sum(
    d.OverallWidth * d.OverallHeight * scale(m)
    for m in models.values()
    for d in m.by_type("IfcDoor")
)
print(f"door leaf area with the scale applied once: {wrong:.2f} m2")
