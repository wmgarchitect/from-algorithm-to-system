"""4 x 4 transformation matrices on plain tuples (chapter 4.2).

A matrix is a tuple of four rows. A point (x, y, z) is treated as
(x, y, z, 1) and a vector as (x, y, z, 0), so a translation moves
points and leaves vectors alone.
"""

import math

Mat = tuple[tuple[float, ...], ...]


def identity() -> Mat:
    return tuple(
        tuple(1.0 if i == j else 0.0 for j in range(4))
        for i in range(4)
    )


def matmul(a: Mat, b: Mat) -> Mat:
    """a @ b: the transformation that applies b first, then a."""
    return tuple(
        tuple(
            sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)
        )
        for i in range(4)
    )


def chain(*ms: Mat) -> Mat:
    """One matrix that applies ms in the order they are given."""
    out = identity()
    for m in ms:
        out = matmul(m, out)
    return out


def translation(dx: float, dy: float, dz: float) -> Mat:
    return (
        (1.0, 0.0, 0.0, dx),
        (0.0, 1.0, 0.0, dy),
        (0.0, 0.0, 1.0, dz),
        (0.0, 0.0, 0.0, 1.0),
    )


def scaling(sx: float, sy: float, sz: float) -> Mat:
    return (
        (sx, 0.0, 0.0, 0.0),
        (0.0, sy, 0.0, 0.0),
        (0.0, 0.0, sz, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


def rotation(axis, degrees: float) -> Mat:
    """Rotation about an axis through the origin, by the right-hand
    rule (Rodrigues' formula)."""
    n = math.sqrt(sum(c * c for c in axis))
    x, y, z = (c / n for c in axis)
    a = math.radians(degrees)
    c, s, t = math.cos(a), math.sin(a), 1 - math.cos(a)
    return (
        (t * x * x + c, t * x * y - s * z, t * x * z + s * y, 0.0),
        (t * x * y + s * z, t * y * y + c, t * y * z - s * x, 0.0),
        (t * x * z - s * y, t * y * z + s * x, t * z * z + c, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


def mirror(normal) -> Mat:
    """Reflection in the plane through the origin with this normal."""
    n = math.sqrt(sum(c * c for c in normal))
    u = [c / n for c in normal]
    rows = [
        [(1.0 if i == j else 0.0) - 2 * u[i] * u[j] for j in range(3)]
        for i in range(3)
    ]
    return tuple(tuple(r + [0.0]) for r in rows) + (
        (0.0, 0.0, 0.0, 1.0),
    )


def about(point, m: Mat) -> Mat:
    """m with `point` as its centre: move the point to the origin,
    apply m, move it back."""
    px, py, pz = point
    return chain(translation(-px, -py, -pz), m, translation(px, py, pz))


def apply_point(m: Mat, p) -> tuple[float, float, float]:
    x, y, z = p
    return tuple(
        m[i][0] * x + m[i][1] * y + m[i][2] * z + m[i][3]
        for i in range(3)
    )  # type: ignore[return-value]


def apply_vector(m: Mat, v) -> tuple[float, float, float]:
    x, y, z = v
    return tuple(
        m[i][0] * x + m[i][1] * y + m[i][2] * z for i in range(3)
    )  # type: ignore[return-value]


def fmt(p) -> str:
    return "(" + ", ".join(f"{round(c, 3) + 0.0:g}" for c in p) + ")"


def show(m: Mat) -> None:
    for row in m:
        print("  ".join(f"{round(c, 3) + 0.0:7.3f}" for c in row))
