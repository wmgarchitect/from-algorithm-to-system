"""An occupancy check with the file, the rules and the output mixed."""

import csv
import json
from math import ceil


def check_storey(storey):
    with open("data/factors.json", encoding="utf-8") as f:
        factors = json.load(f)
    with open("data/rooms.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["storey"] != storey:
                continue
            per_person = factors.get(row["use"])
            if per_person is None:
                print(f"{row['name']}: unknown use {row['use']!r}")
                continue
            load = ceil(float(row["area"]) / per_person)
            need = 1 if load <= 60 else 2 if load <= 600 else 3
            if int(row["exits"]) < need:
                print(
                    f"{row['name']}: {load} people, needs {need} exits"
                )


check_storey("L02")
