"""Chapter 4.7 task: regions with holes.

A ring is a list of (x, y) vertices, closed implicitly, in either
direction. A region is an outer ring and a sequence of hole rings
that lie inside it and do not touch each other. Inputs are never
changed.
"""


def locate(p, outer, holes=(), tol: float = 1e-9) -> str:
    """ "boundary" when p is within tol of an edge of any ring;
    otherwise "inside" when p is inside the outer ring and not
    inside any hole; otherwise "outside"."""
    raise NotImplementedError("Chapter 4.7 task")


def area(outer, holes=()) -> float:
    """The region's area: the outer ring's minus its holes',
    whatever direction each ring is listed in."""
    raise NotImplementedError("Chapter 4.7 task")


def centroid(outer, holes=()) -> tuple[float, float]:
    """The region's centre of area, holes taken into account."""
    raise NotImplementedError("Chapter 4.7 task")
