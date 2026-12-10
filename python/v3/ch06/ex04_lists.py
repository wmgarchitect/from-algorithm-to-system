"""Models mix dicts and lists: one set_at for both."""

from nested import nested_get, nested_update, round1

block = {
    "name": "Block A",
    "levels": [
        {"code": "L01", "elevation": 0.0, "height": 3.21},
        {"code": "L02", "elevation": 3.21, "height": 2.847},
    ],
}

path = ["levels", 1, "height"]
new_block = nested_update(block, path, round1)
print(nested_get(new_block, path), nested_get(block, path))
print(new_block["levels"][0] is block["levels"][0])
print(new_block["levels"] is block["levels"])
print(nested_get(block, []) is block)
try:
    nested_update(block, ["levels", 2, "height"], round1)
except IndexError as error:
    print("IndexError:", error)
