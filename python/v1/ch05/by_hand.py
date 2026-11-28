"""By hand: predict every printed line before you run this."""
import json
from pathlib import Path

p = Path("out") / "L01" / "doors.csv"
print(p.name, p.suffix, p.parent.name)
print(p.with_name("walls.csv"))

doc = json.loads('{"id": "D1", "width": 900, "pset": null,'
                 ' "tags": ["fire", "exit"], "external": false}')
print(doc["pset"], doc["external"], len(doc["tags"]))
print(json.dumps({"levels": (0, 3200), 1: True}))
print(json.loads(json.dumps({1: "a"})) == {1: "a"})
print("850".isdigit(), " 850".isdigit(), "8.5".isdigit())
