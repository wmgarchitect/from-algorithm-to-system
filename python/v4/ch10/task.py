"""Chapter 4.10 task: closed sections of a closed mesh.

verts is a list of 3-tuples; faces a list of vertex index triples,
anticlockwise seen from outside; the mesh is closed and
consistently oriented. A plane is a point on it and a normal (any
length). Inputs are never changed.
"""


def section(verts, faces, origin, normal) -> list[list[tuple]]:
    """The closed loops where the plane cuts the mesh. Each loop is
    a list of distinct points (3-tuples of floats, not repeating the
    first at the end), oriented so that the solid lies on its left
    seen from the side the normal points to: outer boundaries run
    anticlockwise, holes clockwise. Each loop starts at its smallest
    point (tuple order); loops are sorted by their first point. A
    vertex exactly on the plane counts as above it, so a plane
    through vertices gives clean loops through those vertices."""
    raise NotImplementedError("Chapter 4.10 task")
