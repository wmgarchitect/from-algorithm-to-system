"""One door in three files: its aspects and their fingerprints."""

from fingerprint import aspects, snapshot
from versions import reexport, week1, week2

first = week1()
second = reexport(week2(first))
door = next(d for d in first.by_type("IfcDoor") if d.Name == "D-06")
for name, value in aspects(door).items():
    print(f"{name:15}{str(value)[:56]}")

files = {
    "week 1": first,
    "week 1 again": reexport(first),
    "week 2": second,
}
print(f"{'':15}" + "  ".join(f"{k:12}" for k in files).rstrip())
rows = {k: snapshot(m)[door.GlobalId] for k, m in files.items()}
for aspect in ("attributes", "properties", "placement"):
    line = "  ".join(f"{rows[k][aspect]:12}" for k in files)
    print(f"{aspect:15}{line.rstrip()}")
