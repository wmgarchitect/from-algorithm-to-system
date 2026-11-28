"""A Protocol describes what an object can do, not what it is."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Rule(Protocol):
    id: str

    def check(self, element): ...


class FireRule:
    id = "fire_rating"

    def check(self, element):
        return None if element.get("FireRating") else "missing"


class WidthRule:
    def __init__(self, min_width):
        self.id = "door_width"
        self.min_width = min_width

    def check(self, element):
        return None


class Note:
    id = "note"


for obj in [FireRule(), WidthRule(900), Note(), "check"]:
    print(type(obj).__name__, isinstance(obj, Rule))
