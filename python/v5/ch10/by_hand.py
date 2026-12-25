"""Predict every line before you run it."""

import specs
from clinic_full import build
from delivery import verdicts
from mini import evaluate

m = build()
doors = {
    "name": "d",
    "applies": [("entity", "IFCDOOR")],
    "requires": [("property", "Pset_DoorCommon", "FireRating")],
}
r = evaluate(m, doors)
print(len(r["not applicable"]), len(r["pass"]), len(r["fail"]))
walls = {
    "name": "w",
    "applies": [("entity", "IFCWALL")],
    "requires": [],
}
r = evaluate(m, walls)
print(len(r["pass"]), len(r["fail"]))
ramps = {
    "name": "r",
    "applies": [("entity", "IFCRAMP")],
    "requires": [("property", "Pset_RampCommon", "RequiredSlope")],
}
r = evaluate(m, ramps)
print(len(r["not applicable"]), len(r["pass"]), len(r["fail"]))
doc = specs.build()
doc.validate(m)
print([v for _, v, _ in verdicts(doc)].count("pass"))
print(sum(len(s.applicable_entities) for s in doc.specifications))
