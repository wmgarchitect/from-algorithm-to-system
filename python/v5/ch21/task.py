"""Chapter 5.21 task: references that almost match.

A book is a dict of sheets, each a list of rows (dicts of text),
as cobie.from_model returns it. You may import cobie.py for SHEETS,
REFERENCES, NA and key_column. Do not import check.py or
handover.py.
"""


def key(text) -> str:
    """The comparison form of a name: Unicode compatibility form
    (NFKC), no whitespace at the ends, every run of whitespace
    inside as one space, case folded."""
    raise NotImplementedError("Chapter 5.21 task")


def duplicates(names) -> list[list[str]]:
    """Groups of names that a careless system would take for one
    another: every group of two or more entries of `names` with the
    same key, repeats included. Each group sorted, and the groups
    sorted."""
    raise NotImplementedError("Chapter 5.21 task")


def resolve(value, names) -> tuple:
    """What a reference points to among `names`:
    ("empty", None)   the value is "" or n/a
    ("exact", name)   a name equal to the value, character for
                      character
    ("near", name)    no equal name, but one with the same key;
                      of several, the first in sorted order
    ("missing", None) none of these."""
    raise NotImplementedError("Chapter 5.21 task")


def broken(book) -> list[tuple]:
    """Every reference of cobie.REFERENCES that is not exact, as
    (sheet, row key, column, value, status, suggestion), sorted.
    A cell may hold several names divided by commas; each is
    resolved by itself, with the spaces around it removed. The
    suggestion is the name resolve found, or None."""
    raise NotImplementedError("Chapter 5.21 task")
