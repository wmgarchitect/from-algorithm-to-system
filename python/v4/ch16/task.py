"""Chapter 4.16 task: finding repeated panels.

A panel is a sequence of four 3D corners in order round it. Two
panels have the same shape when one is a copy of the other moved,
turned or mirrored: then some matching of their corners, starting
at any corner and going round either way, makes all four sides and
both diagonals equal. Inputs are never changed.
"""


def same_shape(p, q, tol=0.001) -> bool:
    """True when some matching of corners (4 starting corners times
    2 directions) makes the six distances of p and q agree within
    tol. Raise ValueError when tol is negative or a panel does not
    have four corners."""
    raise NotImplementedError("Chapter 4.16 task")


def group(panels, tol=0.001):
    """Panel types. Panels are taken in order; each joins the first
    type whose representative (the first panel of that type) has the
    same shape, or starts a new type. Returns (types, reps): one type
    number per panel, and the index of each type's representative.
    Raise ValueError when tol is negative."""
    raise NotImplementedError("Chapter 4.16 task")
