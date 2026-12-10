"""Chapter 4.5 task: principal directions, panel classes and warp.

A surface is a function S(u, v) -> (x, y, z). Vectors are 3-tuples.
"""


def principal_directions(S, u: float, v: float, h: float = 1e-4):
    """(k1, d1, k2, d2): the principal curvatures k1 >= k2 at (u, v)
    and their unit directions in space, tangent to the surface and
    perpendicular to each other. Curvature signs follow the normal
    Su x Sv. Derivatives by central differences with step h. At an
    umbilic (k1 == k2 within 1e-9) any perpendicular pair of tangent
    directions is acceptable."""
    raise NotImplementedError("Chapter 4.5 task")


def classify(k1: float, k2: float, flat_radius: float) -> str:
    """ "flat" when both radii are at least flat_radius; "single"
    when exactly one is; otherwise "synclastic" (both curvatures of
    one sign: dome or bowl) or "anticlastic" (opposite signs:
    saddle). A curvature of 0 is an infinite radius."""
    raise NotImplementedError("Chapter 4.5 task")


def quad_warp(a, b, c, d) -> float:
    """How far a quadrilateral panel a, b, c, d (in order around it)
    is from flat: the shortest distance between its diagonals a-c and
    b-d. 0 for a planar panel; for parallel diagonals, the distance
    between the two lines."""
    raise NotImplementedError("Chapter 4.5 task")
