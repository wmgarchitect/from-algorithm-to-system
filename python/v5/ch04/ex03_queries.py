"""Queries are by_type plus ordinary Python."""

from collections import Counter

import ifcopenshell.util.element as element

from clinic import build

model = build()
doors = model.by_type("IfcDoor")

wide = sorted(d.Name for d in doors if d.OverallWidth > 0.95)
print(len(wide), "doors wider than 0.95 m:", " ".join(wide))

per_type = Counter(element.get_type(d).Name for d in doors)
for name, n in sorted(per_type.items()):
    print(f"{n:3} {name}")

per_storey = Counter(
    element.get_container(e).Name for e in model.by_type("IfcElement")
)
print(dict(sorted(per_storey.items())))

d6 = next(d for d in doors if d.Name == "D-06")
print(
    "refer to D-06:",
    ", ".join(sorted(r.is_a() for r in model.get_inverse(d6))),
)
