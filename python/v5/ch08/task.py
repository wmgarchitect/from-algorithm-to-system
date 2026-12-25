"""Chapter 5.8 task: the clinic as a graph of rooms.

Use the space boundaries, the placements and the property sets of
the model. Do not import this chapter's spaces.py or routes.py.
Distances are in plan, in metres, measured from the centre of a
room's bounding box through the points of the doors, and a stair
costs its number of risers times the slope length of one step.
"""


def neighbours(model, space) -> list[tuple]:
    """Sorted (connector, other side) pairs for the space with this
    name: every door or stair that bounds it, with the name of the
    space on its other side, or None when there is none. Raise
    ValueError for a name that is not a space."""
    raise NotImplementedError("Chapter 5.8 task")


def doors_to_exit(model) -> dict:
    """{space name: the fewest doors and stairs to pass to get
    outside through a fire exit}, None for a space with no way
    out."""
    raise NotImplementedError("Chapter 5.8 task")


def zone_areas(model) -> dict:
    """{zone name: the NetFloorArea of its spaces added up}, with
    the key None for the spaces that are in no zone."""
    raise NotImplementedError("Chapter 5.8 task")


def travel(model, space, closed=()) -> float | None:
    """Metres from the centre of the space to the nearest fire
    exit, through the doors, rounded to two decimals; None when
    there is no way out. Connectors named in closed are shut."""
    raise NotImplementedError("Chapter 5.8 task")
