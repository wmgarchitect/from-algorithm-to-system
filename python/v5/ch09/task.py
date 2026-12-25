"""Chapter 5.9 task: codes with their source, and a mapping that
respects the tree.

Do not import this chapter's classify.py or report.py, and do not
use ifcopenshell.util.classification.
"""


def code_of(element, system) -> tuple | None:
    """(code, "own") when the element itself carries a reference
    in the classification system with this name, (code, "type")
    when only its type does, None when neither. Own wins."""
    raise NotImplementedError("Chapter 5.9 task")


def lookup(table, code, separator="_"):
    """The value of the longest key of the table that is the code
    or one of the codes above it, counted in whole segments: the
    key EF_25 covers EF_25_10 and does not cover EF_250. None when
    no key covers the code. The order of the table must not
    matter."""
    raise NotImplementedError("Chapter 5.9 task")


def rollup(model, system, levels) -> dict:
    """{code cut to `levels` segments after the table letters: how
    many elements}. A code with fewer segments is counted as it is.
    Elements with no code in the system are counted under None."""
    raise NotImplementedError("Chapter 5.9 task")


def sections(model, system, table) -> dict:
    """{value of the table: how many elements it covers}, with the
    key None for the elements that have no code or whose code no
    key covers."""
    raise NotImplementedError("Chapter 5.9 task")
