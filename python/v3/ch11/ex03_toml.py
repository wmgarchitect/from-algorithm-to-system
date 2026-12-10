"""TOML: the same data, with comments, read by the standard library."""

import json
import tomllib

with open("data/standard.toml", "rb") as f:
    from_toml = tomllib.load(f)
with open("data/standard.json", encoding="utf-8") as f:
    from_json = json.load(f)
print(from_toml == from_json)
print(from_toml["rules"][2])
