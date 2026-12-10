"""Chapter 4.4 task: a fast NURBS evaluator and division by length.

Control points are 3-tuples, weights positive numbers, and knots a
full clamped knot vector of len(ctrl) + degree + 1 values. Inputs
are never changed.
"""


def find_span(knots, degree: int, u: float) -> int:
    """The index k with knots[k] <= u < knots[k + 1] and
    degree <= k <= n, where n = len(knots) - degree - 2. At the
    end of the domain, u == knots[n + 1], return n. Raise
    ValueError when u is outside [knots[degree], knots[n + 1]]."""
    raise NotImplementedError("Chapter 4.4 task")


def basis_funs(knots, degree: int, span: int, u: float) -> list[float]:
    """The degree + 1 basis functions that can be non-zero at u,
    N(span - degree), ..., N(span), without recursion."""
    raise NotImplementedError("Chapter 4.4 task")


def nurbs_point(ctrl, weights, degree: int, knots, u: float):
    """The point at u, as a 3-tuple of floats, using find_span and
    basis_funs, so that only degree + 1 control points are used."""
    raise NotImplementedError("Chapter 4.4 task")


def divide_by_length(ctrl, weights, degree, knots, length: float):
    """Parameters at arc lengths 0, length, 2 * length, ... along
    the curve, as far as the total length allows, measured on a
    polyline of 2000 equal parameter steps and interpolated
    linearly in between. Raise ValueError if length <= 0."""
    raise NotImplementedError("Chapter 4.4 task")
