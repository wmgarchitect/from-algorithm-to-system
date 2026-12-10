"""Chapter 4.8 task: Delaunay by Bowyer-Watson, and the emptiest spot.

Points are distinct (x, y) pairs. Inputs are never changed.
"""


def delaunay(points) -> list[tuple[int, int, int]]:
    """The Delaunay triangulation of the points, built incrementally
    (Bowyer-Watson) in better than O(n^4) time: triangles as index
    triples, each anticlockwise, the list sorted. Assumes no four
    points on one circle. Fewer than three points, or all points on
    one line, give []."""
    raise NotImplementedError("Chapter 4.8 task")


def farthest_point(sites, xmin, ymin, xmax, ymax):
    """The point of the rectangle [xmin, xmax] x [ymin, ymax] whose
    distance to the nearest site is largest, and that distance, as
    ((x, y), d). It is a rectangle corner, a Voronoi vertex inside
    the rectangle, or a point where a bisector of two sites meets
    the rectangle's edge. sites is not empty."""
    raise NotImplementedError("Chapter 4.8 task")
