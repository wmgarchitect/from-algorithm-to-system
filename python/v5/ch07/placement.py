"""Local placements as 4x4 matrices, in plain Python. A matrix is
a list of four rows; lengths stay in the units of the file."""

import math


def frame(axes) -> list[list[float]]:
    """The matrix of an IfcAxis2Placement3D: the columns are its x,
    y and z axes and its origin, written in the parent's frame."""
    o = axes.Location.Coordinates
    z = axes.Axis.DirectionRatios if axes.Axis else (0.0, 0.0, 1.0)
    x = (
        axes.RefDirection.DirectionRatios
        if axes.RefDirection
        else (1.0, 0.0, 0.0)
    )
    z = _unit(z)
    lean = sum(a * b for a, b in zip(x, z))
    x = _unit([a - lean * b for a, b in zip(x, z)])
    y = [
        z[1] * x[2] - z[2] * x[1],
        z[2] * x[0] - z[0] * x[2],
        z[0] * x[1] - z[1] * x[0],
    ]
    rows = [[x[i], y[i], z[i], o[i]] for i in range(3)]
    return rows + [[0.0, 0.0, 0.0, 1.0]]


def _unit(v):
    length = math.sqrt(sum(a * a for a in v))
    return [a / length for a in v]


def times(a, b):
    """The matrix product a b: do b first, then a."""
    return [
        [sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)]
        for i in range(4)
    ]


def chain(placement) -> list:
    """The local placements from the outermost down to this one."""
    links = []
    while placement is not None:
        links.append(placement)
        placement = placement.PlacementRelTo
    return links[::-1]


def world(placement):
    """The matrix that takes local coordinates to world coordinates:
    the frames of the chain multiplied from the outside in."""
    matrix = frame(placement.RelativePlacement)
    parent = placement.PlacementRelTo
    if parent is None:
        return matrix
    return times(world(parent), matrix)


def apply(matrix, point):
    """A point (x, y, z) moved by a matrix."""
    p = (*point, 1.0)
    return tuple(
        sum(row[k] * p[k] for k in range(4)) for row in matrix[:3]
    )
