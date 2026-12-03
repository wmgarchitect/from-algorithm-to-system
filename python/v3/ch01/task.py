"""Chapter 3.1 task: a floor-finish take-off, built in three kinds.

Data: a room is {"id": str, "finish": str, "area": float,
"perimeter": float}, read from lines such as
"R-101;oak;14.5;15.4". An empty finish is kept as "".

Calculations: parse_room, takeoff, problems, report_lines.
Actions: read_rooms and main, and nothing else.
"""

from typing import Any

Room = dict[str, Any]


def parse_room(line: str) -> Room:
    """One line -> a room. ValueError if the line does not have four
    fields or area or perimeter is not a number."""
    raise NotImplementedError("Chapter 3.1 task")


def takeoff(rooms: list[Room]) -> dict[str, dict[str, float]]:
    """finish -> {"area": total m2, "skirting": total m}, both
    rounded to 2 decimals. Rooms without a finish are left out."""
    raise NotImplementedError("Chapter 3.1 task")


def problems(rooms: list[Room]) -> list[str]:
    """'R-103: missing finish' and 'R-104: area must be positive',
    in the order of the rooms, a room's lines in that order."""
    raise NotImplementedError("Chapter 3.1 task")


def report_lines(rooms: list[Room]) -> list[str]:
    """One line per finish in the take-off, sorted by finish, as
    f"{finish:<9} {area:6.2f} m2 {skirting:6.2f} m skirting";
    then the problems; then f"{len(rooms)} rooms, {n} problems"."""
    raise NotImplementedError("Chapter 3.1 task")


def read_rooms(path: str) -> list[Room]:
    """Action: the rooms in a file, skipping blank lines and lines
    that start with '#'."""
    raise NotImplementedError("Chapter 3.1 task")


def main(path: str) -> None:
    """Action: print the report for the file, one line at a time."""
    raise NotImplementedError("Chapter 3.1 task")
