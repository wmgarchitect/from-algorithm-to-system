"""Chapter 5.16 task: write room departments, safely.

`doc` is Revit-shaped: collect("Rooms") gives elements with id,
name and param(name) (an object with value and read_only, or None);
doc.set(element id, name, value) changes a parameter and is allowed
only inside `with doc.transaction(title):`. Do not import this
chapter's doorcheck.py. Write for any Python: no f-strings needed.
"""


def changes(doc, wanted):
    """The sorted list of (element id, "Department", value) that
    would make every room's Department what `wanted` says, where
    wanted maps a room name to a department. A room that is not in
    wanted must end with no department (value None). Rooms that are
    already right give no change."""
    raise NotImplementedError("Chapter 5.16 task")


def apply(doc, changes, title):
    """Make all the changes inside one transaction and return how
    many were made. With no changes, open no transaction and return
    0. If any change fails, none remains and the error is raised."""
    raise NotImplementedError("Chapter 5.16 task")


def run(doc, wanted, title="Set departments"):
    """changes, then apply. Returns {"changed": n, "unknown": [the
    names in wanted that are not rooms, sorted]}."""
    raise NotImplementedError("Chapter 5.16 task")
