"""Chapter 3.2 task: refactor legacy_daylight.py.

Same output as legacy_daylight.check for one run on any valid file,
and the same output again on a second run. A space is
{"name": str, "floor": float, "glazing": float, "use": str},
read from lines such as "Bed 1;14.0;1.8;Bedroom".
"""

from typing import Any

Space = dict[str, Any]

MINIMUM = 10.0
HABITABLE = ("bedroom", "living", "kitchen", "study")


def parse_space(line: str) -> Space:
    """One line -> a space. ValueError if the line does not have
    four fields, or floor or glazing is not a number."""
    raise NotImplementedError("Chapter 3.2 task")


def glazing_ratio(space: Space) -> float:
    """Glazing area as a share of floor area, in per cent."""
    raise NotImplementedError("Chapter 3.2 task")


def needs_daylight(space: Space, habitable: tuple[str, ...]) -> bool:
    """True if the space's use, in any capitals, is habitable."""
    raise NotImplementedError("Chapter 3.2 task")


def space_line(
    space: Space, minimum: float, habitable: tuple[str, ...]
) -> str:
    """The line the legacy script prints for this space."""
    raise NotImplementedError("Chapter 3.2 task")


def report_lines(
    spaces: list[Space], minimum: float, habitable: tuple[str, ...]
) -> list[str]:
    """Every line the legacy script prints for these spaces."""
    raise NotImplementedError("Chapter 3.2 task")


def read_spaces(path: str) -> list[Space]:
    """Action: the spaces in a file, skipping blank lines."""
    raise NotImplementedError("Chapter 3.2 task")


def main(
    path: str,
    minimum: float = MINIMUM,
    habitable: tuple[str, ...] = HABITABLE,
) -> None:
    """Action: print the report for the file."""
    raise NotImplementedError("Chapter 3.2 task")
