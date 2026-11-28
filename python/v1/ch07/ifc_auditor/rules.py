"""Rules: objects with an id and a check(element) method."""
from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@runtime_checkable
class Rule(Protocol):
    """Anything with an id and a check method is a rule."""

    id: str

    def check(self, element): ...


@dataclass(frozen=True)
class FireRatingRule:
    """Elements of these types need a fire rating."""

    types: frozenset = frozenset({"IfcWall", "IfcDoor", "IfcSlab"})
    id: str = "fire_rating"

    def check(self, element):
        if element.type not in self.types:
            return None
        if not element.prop("FireRating"):
            return "missing FireRating"
        return None


@dataclass(frozen=True)
class DoorWidthRule:
    """Doors need a clear width of at least min_width mm."""

    min_width: int = 900
    id: str = "door_width"

    def check(self, element):
        if element.type != "IfcDoor":
            return None
        width = element.prop("Width")
        if width is None:
            return "missing Width"
        if width < self.min_width:
            return f"Width {width} below {self.min_width}"
        return None


@dataclass(frozen=True)
class StoreyRule:
    """Every element needs a storey."""

    id: str = "storey"

    def check(self, element):
        return None if element.storey else "no storey"


DEFAULT_RULES = (FireRatingRule(), DoorWidthRule(), StoreyRule())
