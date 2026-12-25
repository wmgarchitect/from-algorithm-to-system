"""Chapter 5.15 task: values out of a Revit-shaped document, in SI.

`doc` offers get(id) and collect(category, types=False); an element
has id, name, type_id and param(name), which returns an object with
storage, value and read_only, or None. All lengths in the document
are in feet and all areas in square feet. Do not import this
chapter's reading.py.
"""


def lookup(doc, element, name) -> tuple:
    """(value, "instance") or (value, "type"): the element's own
    parameter if it has one with this name, else its type's.
    The value is None when the parameter has no value, or is an
    ElementId below zero. Raise KeyError when neither the element
    nor its type has the parameter."""
    raise NotImplementedError("Chapter 5.15 task")


def metres(doc, element, name) -> float | None:
    """A length parameter in metres, or None when it has no value."""
    raise NotImplementedError("Chapter 5.15 task")


def storeys(doc) -> dict:
    """{level name: its Elevation in metres, rounded to 3 places}."""
    raise NotImplementedError("Chapter 5.15 task")


def area_by_storey(doc) -> dict:
    """{level name: the areas of its rooms added up, in square
    metres, rounded to 2 places}. Rooms whose Level has no value
    are counted under the key None; rooms without an area add
    nothing."""
    raise NotImplementedError("Chapter 5.15 task")
