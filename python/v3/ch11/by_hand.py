"""Predict every line before you run it."""

import json

print(isinstance(True, int), True + 1, isinstance(1.0, int))
data = json.loads('{"width": "850", "ok": true, "n": 2.0}')
print(type(data["width"]).__name__, data["ok"], data["n"] == 2)
office = {"door": 850, "ramp": 12}
project = {"door": 900}
print({**office, **project}, {**project, **office})
print(json.dumps({"rules": [], "name": None}))
