"""Measuring an element from its triangles, in world coordinates
and in metres."""

import ifcopenshell.geom

SETTINGS = ifcopenshell.geom.settings()
SETTINGS.set("use-world-coords", True)


def mesh(element):
    """(points, triangles): points as (x, y, z) in metres, triangles
    as three indices into the points."""
    geometry = ifcopenshell.geom.create_shape(
        SETTINGS, element
    ).geometry
    v, f = geometry.verts, geometry.faces
    points = [tuple(v[i : i + 3]) for i in range(0, len(v), 3)]
    triangles = [tuple(f[i : i + 3]) for i in range(0, len(f), 3)]
    return points, triangles


def bbox(points):
    """The lowest and the highest corner of the bounding box."""
    return (
        tuple(min(p[i] for p in points) for i in range(3)),
        tuple(max(p[i] for p in points) for i in range(3)),
    )


def _cross(a, b, c):
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def volume(points, triangles) -> float:
    """The volume of a closed mesh: the signed volumes of the
    tetrahedra from the origin to each triangle, added up."""
    total = 0.0
    for i, j, k in triangles:
        a, b, c = points[i], points[j], points[k]
        n = _cross((0.0, 0.0, 0.0), b, c)
        total += sum(a[m] * n[m] for m in range(3)) / 6.0
    return abs(total)


def floor_area(points, triangles) -> float:
    """The area of the triangles that face straight down."""
    total = 0.0
    for i, j, k in triangles:
        n = _cross(points[i], points[j], points[k])
        size = sum(c * c for c in n) ** 0.5
        if size > 0 and n[2] / size < -0.999:
            total += size / 2.0
    return total
