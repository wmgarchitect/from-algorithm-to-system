"""Chapter 4.2 task: undoing transformations and moving normals.

A matrix is a tuple of four rows of four floats; lists are accepted
as input and never changed. An affine matrix has (0, 0, 0, 1) as its
last row. Vectors are 3-tuples.
"""

Mat = tuple[tuple[float, ...], ...]


def inverse(m) -> Mat:
    """The inverse of an affine matrix: the matrix that undoes m.
    Raise ValueError when the last row is not (0, 0, 0, 1), or when
    the determinant of the 3 x 3 part is within 1e-12 of 0."""
    raise NotImplementedError("Chapter 4.2 task")


def transform_normal(m, n) -> tuple[float, float, float]:
    """The unit normal, after m, of a surface whose unit normal was
    n before it: n times the inverse transpose of m's 3 x 3 part,
    made unit length. Raise ValueError when m cannot be inverted."""
    raise NotImplementedError("Chapter 4.2 task")


def is_rigid(m, tol: float = 1e-9) -> bool:
    """True when m only rotates and translates: affine, its 3 x 3
    part has unit, perpendicular columns, and its determinant is +1,
    all within tol."""
    raise NotImplementedError("Chapter 4.2 task")
