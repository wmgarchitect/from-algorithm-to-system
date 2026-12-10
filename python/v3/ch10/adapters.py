"""The edge: each adapter connects one port to one part of the world."""

import csv
import json


class CsvRooms:
    def __init__(self, path):
        self.path = path

    def rooms(self, storey):
        with open(self.path, encoding="utf-8") as f:
            return [
                {
                    "name": row["name"],
                    "use": row["use"],
                    "area": float(row["area"]),
                    "exits": int(row["exits"]),
                }
                for row in csv.DictReader(f)
                if row["storey"] == storey
            ]


class JsonFactors:
    def __init__(self, path):
        self.path = path

    def factors(self):
        with open(self.path, encoding="utf-8") as f:
            return json.load(f)


class PrintReport:
    def write(self, lines):
        print("\n".join(lines))
