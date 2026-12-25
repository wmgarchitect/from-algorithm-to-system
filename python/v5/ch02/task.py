"""Chapter 5.2 task: write STEP text, and renumber a file.

The reverse of step.py. Values are the ones parse_value returns:
None, DERIVED, True and False, Enum, Ref, str, int, float, list and
Typed. What you write must read back as the same value.
"""

from step import Instance


def write_value(value) -> str:
    """One value as STEP text: $ for None, * for DERIVED, .T. and
    .F., .NAME. for an Enum, #12 for a Ref, a string in single
    quotes with every apostrophe doubled, an int as digits, a float
    always with a point (3200.0 is written 3200.), a list in
    parentheses with commas and no spaces, and a Typed as
    NAME(value). Raise TypeError for any other kind of value."""
    raise NotImplementedError("Chapter 5.2 task")


def write_line(instance: Instance) -> str:
    """An instance as one statement, with its semicolon:
    #13=IFCRELAGGREGATES('...',$,$,$,#10,(#11));"""
    raise NotImplementedError("Chapter 5.2 task")


def renumber(instances, start=1) -> dict[int, Instance]:
    """New instances numbered start, start + 1, ... in the order of
    their old ids, with every reference changed to match, at any
    depth. The argument is not changed. Raise ValueError when a
    reference points at an id that is not in the file."""
    raise NotImplementedError("Chapter 5.2 task")
