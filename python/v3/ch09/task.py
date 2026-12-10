"""Chapter 3.9 task: a deep module for room schedules.

Callers see three functions. Everything about file formats stays
inside this module.
"""


def load_schedule(text: str) -> list[dict]:
    """Rooms from the text of an exported schedule, in file order,
    each {"name": str, "area": float | None} with the area in m2.

    - A leading byte-order mark and blank lines are ignored.
    - The delimiter is whichever of ",", ";" and tab occurs most
      often in the header line. Fields may be quoted as in CSV.
    - Headers match case-insensitively, ignoring outer spaces.
      Name: "name", "room", "room name", "space".
      Area in m2: "area", "area (m2)", "area m2", "area (m²)",
      "net area". Area in square feet: "area (ft2)", "area (sq ft)",
      converted with 0.09290304 and rounded to 2 places.
    - With "," as delimiter, a comma inside a value is a thousands
      separator. Otherwise a comma is the decimal separator, and
      "." or a space inside a number is a thousands separator.
    - An empty area is None. A row with an empty name is skipped.
    - ValueError naming the column if there is no name or no area
      column.
    """
    raise NotImplementedError("Chapter 3.9 task")


def total_area(rooms: list[dict]) -> float:
    """Sum of the known areas, rounded to 2 places."""
    raise NotImplementedError("Chapter 3.9 task")


def unmeasured(rooms: list[dict]) -> list[str]:
    """Names of the rooms with no area, in order."""
    raise NotImplementedError("Chapter 3.9 task")
