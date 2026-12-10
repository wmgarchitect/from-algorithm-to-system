"""The same kind of rules as data, read from a file anyone can edit."""

import json

from interpret import check

with open("data/standard.json", encoding="utf-8") as f:
    standard = json.load(f)
ELEMENTS = [
    {"id": "D-01", "kind": "door", "width": 900, "swing": "out"},
    {"id": "D-02", "kind": "door", "width": 800, "swing": "slide"},
    {"id": "C-01", "kind": "corridor", "width": 1100},
    {"id": "R-01", "kind": "ramp", "gradient": 0.1},
    {"id": "R-02", "kind": "ramp"},
]
print(standard["name"], "version", standard["version"])
for line in check(ELEMENTS, standard["rules"]):
    print(line)
stricter = [
    dict(r, value=900)
    if r["kind"] == "min" and r["applies_to"] == "door"
    else r
    for r in standard["rules"]
]
print(len(check(ELEMENTS, stricter)), "findings with 900 mm doors")
print(json.dumps(stricter[0]))
