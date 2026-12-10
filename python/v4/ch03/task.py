"""Chapter 4.3 task: welding points and an exact orientation test.

Points are tuples of floats (lists are accepted and never changed).
"""


def orientation(a, b, c) -> int:
    """The exact sign of the turn a -> b -> c in the xy plane: 1 for
    a left turn, -1 for a right turn, 0 when exactly collinear.
    Exact for any float input: no rounding may change the answer."""
    raise NotImplementedError("Chapter 4.3 task")


def weld(points, tol: float):
    """Merge 3D points closer than tol, in time close to linear.

    Points are taken in order. A point within distance tol
    (inclusive) of one or more points already kept maps to the
    earliest of them; otherwise it is kept. Returns (kept, index):
    kept is a list of 3-tuples of floats, index[i] the position in
    kept of point i. Raise ValueError when tol is not positive."""
    raise NotImplementedError("Chapter 4.3 task")
