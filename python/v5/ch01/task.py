"""Chapter 5.1 task: a schedule that does not hide the exceptions.

Work on a bim.Model. An element's effective properties are its
type's properties, overridden by its own. A value an element sets
itself always wins, whatever the value is: False, 0 and "" are
values, not gaps.
"""


def effective(model, guid) -> dict:
    """All properties of the element with this guid: its type's,
    overridden by its own. An element with no type has only its own.
    Return a new dict. Raise KeyError for an unknown guid."""
    raise NotImplementedError("Chapter 5.1 task")


def schedule(model, category, columns) -> list[dict]:
    """One row for each group of elements of the category that share
    a type and the same effective values in every column.

    A row is {"type": type name, "count": n, "marks": element names,
    sorted, and one key per column}. The type name of an element
    with no type is "(no type)", and a column no element of the row
    has is None. Rows are sorted by type name, then by first mark."""
    raise NotImplementedError("Chapter 5.1 task")


def overrides(model, category) -> list[tuple]:
    """(mark, property, type value, own value) for every property an
    element of the category sets differently from its type, sorted.
    Properties the type does not have are not overrides."""
    raise NotImplementedError("Chapter 5.1 task")
