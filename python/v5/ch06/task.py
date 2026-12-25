"""Chapter 5.6 task: values with their source, and numbers with
their unit.

Do not call get_psets or get_pset here: walk the relationships, so
that you know where every value came from.
"""


def prop(element, pset_name, prop_name) -> tuple:
    """(value, source) of a property of an element. The source is
    "own" when a property set attached to the element has it, and
    "type" when only its type's property set has it. The element's
    own value wins, whatever it is. Raise KeyError when neither has
    the property."""
    raise NotImplementedError("Chapter 5.6 task")


def to_metres(model, length) -> float:
    """A length of the model in metres, by the unit it declares."""
    raise NotImplementedError("Chapter 5.6 task")


def door_area(model, door) -> float | None:
    """Overall width times overall height of a door, in square
    metres, or None when either size is missing."""
    raise NotImplementedError("Chapter 5.6 task")


def net_floor_area(models) -> float:
    """The sum, in square metres, of NetFloorArea in
    Qto_SpaceBaseQuantities over all spaces of all the models, each
    read in the area unit its model declares. Spaces without the
    quantity add nothing."""
    raise NotImplementedError("Chapter 5.6 task")
