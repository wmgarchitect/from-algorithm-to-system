"""Chapter 5.20 task: five questions as functions.

`db` is a sqlite3 connection filled by tables.load, with the tables
element, property, space, boundary and code. Every value that comes
from a parameter of these functions must reach the database through
a placeholder (?), never by being put into the SQL text. You may
import tables.py for load; do not import health.py.
"""


def doors_on(db, storey) -> list[str]:
    """The names of the doors on a storey, sorted."""
    raise NotImplementedError("Chapter 5.20 task")


def having(db, pset, name, value) -> list[str]:
    """The sorted names of the elements whose property `name` in
    the set `pset` has this value. True and False are stored as 1
    and 0."""
    raise NotImplementedError("Chapter 5.20 task")


def rooms_containing(db, text) -> list[str]:
    """The sorted names of the spaces whose name contains `text`
    exactly as given, whatever characters it holds: a quote, a per
    cent sign and an underscore are ordinary characters here."""
    raise NotImplementedError("Chapter 5.20 task")


def area_by_zone(db, at_least=0.0) -> list[tuple]:
    """(zone, total area) for every zone whose total is at least
    `at_least`, largest first, then by zone name; spaces in no zone
    are a group of their own, with None as the zone."""
    raise NotImplementedError("Chapter 5.20 task")


def uncoded(db, ifc_class) -> list[str]:
    """The sorted names of the elements of a class that have no
    row in the code table."""
    raise NotImplementedError("Chapter 5.20 task")
