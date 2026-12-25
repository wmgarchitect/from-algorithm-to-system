"""Chapter 5.7 task: where things are, from the placements.

Walk the chain of local placements yourself: do not call
ifcopenshell.util.placement or ifcopenshell.geom here. All results
are in metres, whatever length unit the model declares.
"""


def origin(model, element) -> tuple | None:
    """World coordinates (x, y, z), in metres, of the origin of an
    element's placement, or None when it has no placement."""
    raise NotImplementedError("Chapter 5.7 task")


def to_world(model, element, point) -> tuple:
    """World coordinates, in metres, of a point given in the
    element's own frame and in the model's length unit."""
    raise NotImplementedError("Chapter 5.7 task")


def distance(model, a, b) -> float:
    """Metres between the placement origins of two elements."""
    raise NotImplementedError("Chapter 5.7 task")


def off_level(model, tol=0.01) -> list[str]:
    """Sorted names of the spaces whose placement origin is more
    than tol metres above or below the Elevation of the storey they
    are a part of."""
    raise NotImplementedError("Chapter 5.7 task")
