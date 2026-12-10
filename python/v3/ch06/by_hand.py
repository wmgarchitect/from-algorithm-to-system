"""Predict every line before you run it."""

from nested import nested_update, set_at

a = {"x": [1, 2], "y": {"z": 3}}
b = nested_update(a, ["x", 0], lambda v: v * 10)
print(b["x"], a["x"])
print(b["y"] is a["y"], b is a)
c = set_at(a, "y", {"z": 4})
print(c["y"]["z"], a["y"]["z"])
d = a.copy()
d["x"].append(9)
print(a["x"])
print(nested_update(a, [], sorted))
