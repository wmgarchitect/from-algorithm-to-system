"""@property computes an attribute; @classmethod builds instances."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Room:
    number: str
    width_mm: int
    depth_mm: int

    @property
    def area_m2(self):
        return round(self.width_mm * self.depth_mm / 1_000_000, 2)

    @classmethod
    def from_row(cls, row):
        """Build a Room from a schedule row such as '101;4200;5000'."""
        number, width, depth = row.split(";")
        return cls(number, int(width), int(depth))


office = Room.from_row("101;4200;5000")
print(office)
print(office.area_m2)
print(Room("102", 3600, 4000).area_m2)
