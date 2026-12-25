"""Predict every line before you run it."""

from clinic_full import build
from rules import (
    clear_width,
    fire_doors_close,
    minutes,
    step_free,
    tally,
    travel_within,
)

m = build()
door = {d.Name: d for d in m.by_type("IfcDoor")}
print(minutes("EI 60"), minutes("REI 120"), minutes("E"), minutes(""))
print(
    round(clear_width(m, door["D-01"]), 2),
    round(clear_width(m, door["D-07"]), 2),
)
row = tally(fire_doors_close(m))["F1"]
print(row["pass"], row["fail"], row["n/a"], row["unknown"])
print(sorted(r.subject for r in step_free(m) if r.outcome == "fail"))
print(sum(r.outcome == "pass" for r in travel_within(m, limit=6.0)))
door["D-07"].OverallWidth = None
print(round(clear_width(m, door["D-07"]) or -1, 2))
