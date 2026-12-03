"""What can be a key: hashable values, and a mutable trap."""

grid = {(0, 0): "column C1", (6000, 0): "column C2"}  # tuples: fine
print(grid[(6000, 0)])

try:
    bad = {["A", 1]: "bad"}
except TypeError as error:
    print("TypeError:", error)

print(hash("W-101") == hash("W-101"), hash(1) == hash(1.0))


class Room:
    def __init__(self, name: str) -> None:
        self.name = name

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Room) and self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)


r = Room("R-101")
checked = {r}
r.name = "R-102"  # the key changed after it was stored
print(r in checked, Room("R-101") in checked, len(checked))
