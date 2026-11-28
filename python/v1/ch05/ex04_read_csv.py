"""csv.DictReader turns each row into a dict keyed by the header."""
import csv
from pathlib import Path

rooms = []
with open(Path("data", "rooms.csv"), newline="",
          encoding="utf-8") as f:
    for row in csv.DictReader(f):
        rooms.append(row)

print(rooms[0])
print(type(rooms[0]["Area"]))
areas = [float(r["Area"].removesuffix(" m²")) for r in rooms]
print(areas, sum(areas))
