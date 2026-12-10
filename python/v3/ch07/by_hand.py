"""Predict every line before you run it."""

from math import comb

shared = {"n": 10}
a_seen = shared["n"]
b_seen = shared["n"]
shared["n"] = b_seen + 1
shared["n"] = a_seen + 5
print(shared["n"])
print(comb(4, 2), comb(6, 3), comb(3, 3))
done = []
once = {"fired": False}
for name in ["walls", "slabs", "walls"]:
    if not once["fired"]:
        once["fired"] = True
        done.append(name)
print(done)
jobs = ["v1", "v2", "v3"]
pending = []
for job in jobs:
    pending.clear()
    pending.append(job)
print(pending)
