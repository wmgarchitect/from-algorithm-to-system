"""Testing the application with fakes: no files, no output, fast."""

import time

from fakes import FixedFactors, ListReport, MemoryRooms
from service import check_storey

hall = {
    "name": "Hall",
    "storey": "L00",
    "use": "meeting",
    "area": 900.0,
    "exits": 2,
}
rooms = MemoryRooms([hall, {**hall, "name": "Foyer", "use": "lobby"}])
factors = FixedFactors({"meeting": 1.5})
report = ListReport()
print(check_storey("L00", rooms, factors, report))
print(report.lines)

start = time.perf_counter()
for k in range(2000):
    check_storey("L00", rooms, factors, ListReport())
elapsed = time.perf_counter() - start
print("2000 runs, under a second:", elapsed < 1.0)
