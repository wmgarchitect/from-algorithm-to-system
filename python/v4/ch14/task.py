"""Chapter 4.14 task: non-dominated sorting and crowding (NSGA-II).

A point is a tuple of objective values, all to be minimised. Inputs
are never changed.
"""


def dominates(a, b) -> bool:
    """True when a is no worse than b in every objective and better
    in at least one."""
    raise NotImplementedError("Chapter 4.14 task")


def fronts(points) -> list[list[int]]:
    """Indices sorted into fronts: the first front holds the points
    no other point dominates; each next front holds the points only
    dominated by points of earlier fronts. Each front is sorted."""
    raise NotImplementedError("Chapter 4.14 task")


def crowding(points, front) -> dict[int, float]:
    """Crowding distance of each index in front: for each objective,
    sort the front by it; the two ends get infinity; each other
    point adds the gap between its neighbours divided by the
    objective's range in the front (nothing when the range is 0)."""
    raise NotImplementedError("Chapter 4.14 task")


def select(points, k: int) -> list[int]:
    """NSGA-II survival: take whole fronts while they fit in k, then
    fill up from the next front by largest crowding distance,
    lowest index on a tie. Returns the chosen indices, sorted."""
    raise NotImplementedError("Chapter 4.14 task")
