"""A dictionary finds a value by key, without searching."""

elements = [
    {"id": "W1", "type": "IfcWall", "storey": "L00"},
    {"id": "D1", "type": "IfcDoor", "storey": "L00"},
    {"id": "S1", "type": "IfcSlab", "storey": "L01"},
]

by_id = {}
for element in elements:
    by_id[element["id"]] = element

print(by_id["D1"]["type"])
print("S1" in by_id, "X9" in by_id)
print(by_id.get("X9"), by_id.get("X9", "not in model"))
print(list(by_id))
for key, element in by_id.items():
    print(key, element["storey"])
by_id["D1"]["storey"] = "L02"
print(elements[1]["storey"])
