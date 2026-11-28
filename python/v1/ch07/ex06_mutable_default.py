"""Mutable defaults need default_factory; __post_init__ tidies up."""
from dataclasses import dataclass, field

try:
    @dataclass
    class Storey:
        name: str
        spaces: list = []
except ValueError as err:
    print("ValueError:", err)


@dataclass(frozen=True)
class Level:
    name: str
    spaces: list = field(default_factory=list)

    def __post_init__(self):
        object.__setattr__(self, "name", self.name.strip().upper())
        object.__setattr__(self, "spaces", list(self.spaces))


rooms = ["R101", "R102"]
l01 = Level(" l01", rooms)
rooms.append("R103")
print(l01)
print(Level("L02").spaces is Level("L03").spaces)
