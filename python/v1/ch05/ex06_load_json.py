"""json.load turns a JSON document into dicts, lists and values."""
import json
from pathlib import Path

with open(Path("data", "model.json"), encoding="utf-8") as f:
    doc = json.load(f)

print(type(doc).__name__, sorted(doc))
print(doc["schema"], len(doc["elements"]))
wall = doc["elements"][0]
print(wall["pset"]["IsExternal"], type(wall["pset"]["IsExternal"]))
print(doc["elements"][2]["pset"])
print(json.dumps(wall))
