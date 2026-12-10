"""Chapter 4.17 task: room areas from 3dm files, in square metres.

A room is a closed polyline curve on a layer whose own name (the
last part of its full path) is "Rooms", on any level of the tree.
Its name is the object's name and its use the object's user string
"use". Areas are measured in plan (x and y) and reported in square
metres, whatever units the file was drawn in. Files are never
changed. rhino3dm may be used.
"""


def metres_per_unit(unit: str) -> float:
    """Metres in one unit, for "Millimeters", "Centimeters",
    "Meters", "Inches" and "Feet" (the names rhino3dm uses). Raise
    ValueError for any other name, including "None" and "Unset"."""
    raise NotImplementedError("Chapter 4.17 task")


def room_areas(path) -> list[tuple[str, str, float]]:
    """(layer path, room name, area in m2) for every room in the
    file, sorted by layer path and then by name. Open curves and
    curves that are not polylines are skipped. Raise
    FileNotFoundError when the file does not exist or cannot be
    read, and ValueError when its units are not supported."""
    raise NotImplementedError("Chapter 4.17 task")


def area_by_use(path) -> dict[str, float]:
    """Total room area in m2 for each use; rooms without a "use"
    string are counted under "unassigned"."""
    raise NotImplementedError("Chapter 4.17 task")
