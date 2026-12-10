"""Rules as functions: easy to run, impossible to save or hand over."""

import json

RULES = {
    "door": [lambda el: el["width"] >= 850],
    "corridor": [lambda el: el["width"] >= 1200],
}
door = {"id": "D-02", "kind": "door", "width": 800}
print([rule(door) for rule in RULES[door["kind"]]])
try:
    json.dumps(RULES)
except TypeError as error:
    print("TypeError:", error)
print(RULES["door"][0].__name__)
