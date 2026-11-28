"""Chapter 1.5 task: read a room schedule exported from Revit."""

REQUIRED = ["Number", "Name", "Level", "Area"]


class ScheduleError(ValueError):
    """A schedule file that cannot be read."""


def read_room_schedule(path):
    """Return the rooms in a schedule CSV as a list of dicts.

    See the ticket in chapter 1.5 and tests/test_task.py.
    """
    raise NotImplementedError("Chapter 1.5 task")
