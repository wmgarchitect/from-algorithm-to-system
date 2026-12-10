"""Chapter 3.3 task: a drawing register that never changes.

A register maps a sheet id to a sheet record:
    {"A-101": {"title": "Ground floor plan",
               "revs": [{"rev": "P1", "date": "2026-11-02"}]}}
Every function returns a new register, or a value read from one,
and leaves every argument exactly as it was. Sheets that a change
does not touch are shared with the old register, not copied.
Revisions may arrive as a list or a tuple; new sheets hold lists.
"""

from typing import Any

Register = dict[str, dict[str, Any]]


def add_sheet(register: Register, sheet: str, title: str) -> Register:
    """A new sheet with no revisions. ValueError if it exists."""
    raise NotImplementedError("Chapter 3.3 task")


def issue_revision(
    register: Register, sheet: str, rev: str, date: str
) -> Register:
    """Append {"rev": rev, "date": date} to the sheet's revisions.
    KeyError if the sheet is missing; ValueError if that rev was
    already issued for the sheet."""
    raise NotImplementedError("Chapter 3.3 task")


def retitle(register: Register, sheet: str, title: str) -> Register:
    """The same sheet with a new title. KeyError if missing."""
    raise NotImplementedError("Chapter 3.3 task")


def withdraw(register: Register, sheet: str) -> Register:
    """The register without the sheet. KeyError if missing."""
    raise NotImplementedError("Chapter 3.3 task")


def current_revision(register: Register, sheet: str) -> str | None:
    """The last rev issued for the sheet, or None if none yet."""
    raise NotImplementedError("Chapter 3.3 task")


def changed_sheets(old: Register, new: Register) -> list[str]:
    """Sorted ids of sheets added, withdrawn or changed."""
    raise NotImplementedError("Chapter 3.3 task")
