"""Reading rooms from CSV and printing results."""

import csv

from toolpkg.core import failing


def main(path):
    with open(path, encoding="utf-8") as f:
        rooms = [
            {
                "name": r["name"],
                "area": float(r["area"]),
                "required": float(r["required"]),
            }
            for r in csv.DictReader(f)
        ]
    for name in failing(rooms):
        print(name)
