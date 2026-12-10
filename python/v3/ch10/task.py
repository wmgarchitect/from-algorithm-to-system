"""Chapter 3.10 task: a door-width check as an onion.

The centre (door_load, required_width, door_findings) is made of
calculations: no open, no print, no input. The edge has one adapter
per port. check_level wires them together.
"""

from typing import Protocol


# ---- centre: the domain -------------------------------------------
def door_load(rooms: list[dict], door: str) -> int:
    """People who leave through this door: the sum of "people" over
    the rooms whose "exits" list contains it."""
    raise NotImplementedError("Chapter 3.10 task")


def required_width(load: int) -> int:
    """Clear width in mm for this load: 5 mm per person, never less
    than 850 mm, rounded up to the next 50 mm. (Example rule.)"""
    raise NotImplementedError("Chapter 3.10 task")


def door_findings(
    rooms: list[dict], doors: dict[str, int]
) -> list[str]:
    """For each door in doors (name -> clear width in mm), in sorted
    order of name, f"{door}: {width} mm, needs {need} mm" if it is
    too narrow. Then, sorted, f"{room}: exit {door} not found" for
    every exit a room names that is not in doors."""
    raise NotImplementedError("Chapter 3.10 task")


# ---- ports ---------------------------------------------------------
class RoomSource(Protocol):
    def rooms(self, level: str) -> list[dict]: ...


class DoorSource(Protocol):
    def doors(self, level: str) -> dict[str, int]: ...


class Report(Protocol):
    def write(self, lines: list[str]) -> None: ...


# ---- edge: adapters ------------------------------------------------
class MemoryRooms:
    """Rooms from a list of dicts with "level"; returns copies,
    without the "level" key, of the rooms on that level."""

    def __init__(self, rooms: list[dict]):
        raise NotImplementedError("Chapter 3.10 task")

    def rooms(self, level):
        raise NotImplementedError("Chapter 3.10 task")


class CsvDoors:
    """Doors from a CSV file with columns door, level, width (mm)."""

    def __init__(self, path):
        raise NotImplementedError("Chapter 3.10 task")

    def doors(self, level):
        raise NotImplementedError("Chapter 3.10 task")


class ListReport:
    """Keeps every line written, in .lines."""

    def __init__(self):
        raise NotImplementedError("Chapter 3.10 task")

    def write(self, lines):
        raise NotImplementedError("Chapter 3.10 task")


class FileReport:
    """Writes the lines to a text file, one per line, replacing it."""

    def __init__(self, path):
        raise NotImplementedError("Chapter 3.10 task")

    def write(self, lines):
        raise NotImplementedError("Chapter 3.10 task")


# ---- application ---------------------------------------------------
def check_level(level, rooms, doors, report) -> int:
    """Fetch the rooms and doors of a level, compute the findings,
    write f"{level}: {n} findings" followed by the findings in one
    call to report.write, and return n."""
    raise NotImplementedError("Chapter 3.10 task")
