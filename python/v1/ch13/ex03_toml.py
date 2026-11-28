"""Read settings from TOML; layer defaults, file and command line."""

import tomllib

DEFAULTS = {"min_area": 0.0, "levels": None, "sort": "level"}

with open("data/settings.toml", "rb") as f:
    doc = tomllib.load(f)

print(doc["project"])
print(doc["min_area"], type(doc["min_area"]).__name__)
print(doc["levels"], doc["output"])

from_file = {"min_area": doc["min_area"], "levels": doc["levels"],
             "sort": doc["output"]["sort"]}
from_command_line = {"min_area": 10.0}
settings = DEFAULTS | from_file | from_command_line
print(settings)
