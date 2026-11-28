"""@dataclass writes __init__, __repr__ and __eq__ for you."""
from dataclasses import dataclass, field


@dataclass
class Element:
    id: str
    type: str
    storey: str = ""
    pset: dict = field(default_factory=dict)


wall = Element("W1", "IfcWall", "L00", {"FireRating": "REI60"})
door = Element(id="D1", type="IfcDoor")
print(wall)
print(door)
print(door == Element("D1", "IfcDoor"))
door.pset["Width"] = 900
print(Element("D2", "IfcDoor").pset)
