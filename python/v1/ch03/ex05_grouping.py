"""Group and count with setdefault, defaultdict and Counter."""
from collections import Counter, defaultdict

elements = [
    {"id": "W1", "type": "IfcWall", "storey": "L00"},
    {"id": "W2", "type": "IfcWall", "storey": "L01"},
    {"id": "D1", "type": "IfcDoor", "storey": "L00"},
    {"id": "S1", "type": "IfcSlab", "storey": "L01"},
    {"id": "W3", "type": "IfcWall", "storey": "L00"},
]

groups = {}
for element in elements:
    groups.setdefault(element["storey"], []).append(element["id"])
print(groups)

by_type = defaultdict(list)
for element in elements:
    by_type[element["type"]].append(element["id"])
print(dict(by_type))

counts = Counter(element["type"] for element in elements)
print(counts)
print(counts["IfcWall"], counts["IfcColumn"])
print(counts.most_common(1))
