"""Shallow copies share inner objects; deep copies do not."""
import copy

elements = [
    {"id": "W1", "type": "IfcWall",
     "pset": {"FireRating": "REI60"}},
    {"id": "D1", "type": "IfcDoor",
     "pset": {"FireRating": "EI30"}},
]

shallow = list(elements)
deep = copy.deepcopy(elements)

print(shallow == elements, shallow is elements)
print(shallow[0] is elements[0])
print(deep[0] is elements[0])

elements[0]["pset"]["FireRating"] = "REI120"
print(shallow[0]["pset"]["FireRating"])
print(deep[0]["pset"]["FireRating"])

elements.append({"id": "S1", "type": "IfcSlab", "pset": {}})
print(len(elements), len(shallow), len(deep))
