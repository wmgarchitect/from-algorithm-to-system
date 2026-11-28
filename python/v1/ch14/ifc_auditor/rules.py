"""Rules: objects with an id and a check(element) method."""

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from .model import Element


@runtime_checkable
class Rule(Protocol):
    """Anything with an id and a check method is a rule."""

    @property
    def id(self) -> str: ...

    def check(self, element: Element) -> str | None: ...


@dataclass(frozen=True)
class FireRatingRule:
    """Elements of these types need a fire rating."""

    types: frozenset[str] = frozenset({"IfcWall", "IfcDoor", "IfcSlab"})
    id: str = "fire_rating"

    def check(self, element: Element) -> str | None:
        if element.type not in self.types:
            return None
        if not element.prop("FireRating"):
            return "missing FireRating"
        return None


@dataclass(frozen=True)
class DoorWidthRule:
    """Doors need a clear width of at least min_width mm.

    >>> door = Element("D1", "IfcDoor", "L00", {"Width": 850})
    >>> DoorWidthRule().check(door)
    'Width 850 below 900'
    >>> DoorWidthRule(min_width=850).check(door) is None
    True
    """

    min_width: int = 900
    id: str = "door_width"

    def check(self, element: Element) -> str | None:
        if element.type != "IfcDoor":
            return None
        width = element.prop("Width")
        if width is None:
            return "missing Width"
        if isinstance(width, bool) or not isinstance(
            width, int | float
        ):
            return f"Width is not a number: {width!r}"
        if width < self.min_width:
            return f"Width {width} below {self.min_width}"
        return None


@dataclass(frozen=True)
class StoreyRule:
    """Every element needs a storey."""

    id: str = "storey"

    def check(self, element: Element) -> str | None:
        return None if element.storey else "no storey"


@dataclass(frozen=True)
class KnownStoreyRule:
    """Elements must sit on one of the project's storeys."""

    storeys: frozenset[str]
    id: str = "known_storey"

    def __post_init__(self) -> None:
        names = frozenset(name.strip().upper() for name in self.storeys)
        object.__setattr__(self, "storeys", names)

    def check(self, element: Element) -> str | None:
        if element.storey and element.storey not in self.storeys:
            return f"unknown storey {element.storey!r}"
        return None


DEFAULT_RULES: tuple[Rule, ...] = (
    FireRatingRule(),
    DoorWidthRule(),
    StoreyRule(),
)
