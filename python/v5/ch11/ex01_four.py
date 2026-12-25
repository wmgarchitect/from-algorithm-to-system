"""One rule, four outcomes."""

from collections import Counter

from clinic_full import build
from rules import fire_doors_close

model = build()
results = list(fire_doors_close(model))
print(dict(Counter(r.outcome for r in results)))
print(next(r for r in results if r.outcome == "fail").subject)

# the same model after someone deleted a property from a door type
fire = next(
    t for t in model.by_type("IfcDoorType") if t.Name == "Fire 1000"
)
pset = fire.HasPropertySets[0]
pset.HasProperties = [
    p for p in pset.HasProperties if p.Name != "SelfClosing"
]
results = list(fire_doors_close(model))
print(dict(Counter(r.outcome for r in results)))
for r in results:
    if r.outcome not in ("n/a", "pass"):
        print(f"  {r.subject}: {r.outcome}, {r.note}")
