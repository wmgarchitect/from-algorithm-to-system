"""Chapter 4.9 task: a k-d tree with nearest and radius queries.

Points are tuples of equal length (2D or 3D). Inputs are never
changed. The tree may be any object you like; the tests only pass
it back to your own functions.
"""


def build(points):
    """A k-d tree over the points, built in O(n log^2 n) or better."""
    raise NotImplementedError("Chapter 4.9 task")


def nearest(tree, q) -> tuple[int, float]:
    """(index, distance) of the point nearest to q; on a tie, the
    lowest index. Examines far fewer points than the tree holds
    when the points are spread out."""
    raise NotImplementedError("Chapter 4.9 task")


def within(tree, q, r: float) -> list[int]:
    """Sorted indices of the points at distance <= r from q."""
    raise NotImplementedError("Chapter 4.9 task")
