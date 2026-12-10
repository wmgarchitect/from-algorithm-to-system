"""Predict every line before you run it."""

import json
import math

from tributary import tributary_areas

print(tributary_areas([(0, 0), (4, 0)], 4, 2, cell=1))
print(tributary_areas([(2, 1)], 4, 2, cell=0.5))
print(json.dumps({"ok": True, "n": None}))
print(json.loads("[1, 2.5, true]"))
print(math.ceil(10 / 0.25) * math.ceil(4 / 0.25))
print(type(json.loads("6")) is int, type(json.loads("6.0")))
