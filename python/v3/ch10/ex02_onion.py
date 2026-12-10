"""The same check as an onion, wired to files at the edge."""

from adapters import CsvRooms, JsonFactors, PrintReport
from service import check_storey

rooms = CsvRooms("data/rooms.csv")
factors = JsonFactors("data/factors.json")
for storey in ["L02", "L01"]:
    check_storey(storey, rooms, factors, PrintReport())
