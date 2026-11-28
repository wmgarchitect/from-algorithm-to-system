"""__repr__ and __eq__ decide how objects print and compare."""


class Grid:
    def __init__(self, name, offset):
        self.name = name
        self.offset = offset


class GridLine:
    def __init__(self, name, offset):
        self.name = name
        self.offset = offset

    def __repr__(self):
        return f"GridLine({self.name!r}, {self.offset})"

    def __eq__(self, other):
        if not isinstance(other, GridLine):
            return NotImplemented
        return (self.name, self.offset) == (other.name, other.offset)


print(Grid("A", 0.0) == Grid("A", 0.0))
print(repr(Grid("A", 0.0))[:14])
print(GridLine("A", 0.0) == GridLine("A", 0.0))
print([GridLine("A", 0.0), GridLine("B", 7.2)])
