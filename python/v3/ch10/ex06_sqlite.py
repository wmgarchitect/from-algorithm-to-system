"""Room data moves into a database. Only the edge changes."""

import sqlite3

from adapters import CsvRooms, JsonFactors
from fakes import ListReport
from service import check_storey


class SqliteRooms:
    def __init__(self, connection):
        self.db = connection

    def rooms(self, storey):
        rows = self.db.execute(
            "SELECT name, use, area, exits FROM rooms"
            " WHERE storey = ? ORDER BY rowid",
            (storey,),
        )
        keys = ("name", "use", "area", "exits")
        return [dict(zip(keys, row)) for row in rows]


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE rooms (name, storey, use, area, exits)")
for storey in ["L01", "L02"]:
    for r in CsvRooms("data/rooms.csv").rooms(storey):
        db.execute(
            "INSERT INTO rooms VALUES (?, ?, ?, ?, ?)",
            (r["name"], storey, r["use"], r["area"], r["exits"]),
        )

factors = JsonFactors("data/factors.json")
from_csv, from_db = ListReport(), ListReport()
check_storey("L02", CsvRooms("data/rooms.csv"), factors, from_csv)
check_storey("L02", SqliteRooms(db), factors, from_db)
print(from_db.lines)
print(from_csv.lines == from_db.lines)
