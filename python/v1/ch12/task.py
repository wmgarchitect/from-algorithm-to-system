"""Chapter 1.12 task: find and fix the bugs in summarize_levels.

This function was written in a hurry. It runs without errors on
the example it was tried with, and it is wrong. The tests in
tests/test_task.py describe what it should do. Debug it.
"""

import logging

log = logging.getLogger(__name__)


def summarize_levels(rooms, result={}):
    """Return rooms, area_m2 and largest room number per level.

    rooms: list of dicts with "number", "level" and "area" (text).
    """
    for i in range(1, len(rooms)):
        room = rooms[i]
        level = room["level"].strip()
        area = room["area"]
        entry = result.setdefault(
            level, {"rooms": 0, "area_m2": 0.0, "largest": None,
                    "_max": ""})
        entry["rooms"] += 1
        entry["area_m2"] = round(entry["area_m2"] + float(area), 2)
        if area > entry["_max"]:
            entry["_max"] = area
            entry["largest"] = room["number"]
    for entry in result.values():
        entry.pop("_max", None)
    return result
