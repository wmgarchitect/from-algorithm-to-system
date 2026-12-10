"""Chapter 3.5 task: a room-area report written as chains.

A room is a dict with "name", "storey", "use", "required" (m2) and
"area" (m2, or None if not yet measured). No function changes its
input. No index loops: the tests reject range(len(...)).
"""

from typing import Any, Callable

Room = dict[str, Any]


def measured(rooms: list[Room]) -> list[Room]:
    """The rooms whose area is not None, in their original order."""
    raise NotImplementedError("Chapter 3.5 task")


def with_shortfall(room: Room) -> Room:
    """A copy of a measured room with "short" added:
    round(required - area, 2). The input is unchanged."""
    raise NotImplementedError("Chapter 3.5 task")


def failing(rooms: list[Room]) -> list[Room]:
    """The measured rooms with a shortfall above 0, each with its
    "short" field, in their original order."""
    raise NotImplementedError("Chapter 3.5 task")


def count_by(items: list, key_of: Callable) -> dict:
    """How many items have each key, keys in first-seen order."""
    raise NotImplementedError("Chapter 3.5 task")


def group_by(items: list, key_of: Callable) -> dict:
    """The items with each key, as lists in their original order,
    keys in first-seen order."""
    raise NotImplementedError("Chapter 3.5 task")


def total_by(items: list, key_of: Callable, value_of: Callable) -> dict:
    """The sum of value_of(item) for each key, rounded to 2 places,
    keys in first-seen order."""
    raise NotImplementedError("Chapter 3.5 task")


def worst(rooms: list[Room], n: int) -> list[tuple[str, float]]:
    """(name, short) for the n failing rooms with the largest
    shortfall, largest first; equal shortfalls by name. Fewer than
    n if fewer rooms fail."""
    raise NotImplementedError("Chapter 3.5 task")


def summary(rooms: list[Room]) -> dict:
    """{"measured": number of measured rooms,
    "unmeasured": names of the others, in order,
    "failing": number of failing rooms,
    "by_storey": count_by of the failing rooms by storey,
    "short_by_use": total_by of their shortfall by use,
    "worst": worst(rooms, 3)}"""
    raise NotImplementedError("Chapter 3.5 task")
