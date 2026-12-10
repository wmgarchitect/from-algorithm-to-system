"""Intersections: lines, rays, planes, triangles, meshes (4.10).

Points and vectors are 3-tuples. A plane is a point on it and a
normal.
"""

import math


def sub(a, b):
    return tuple(p - q for p, q in zip(a, b))


def add(a, b):
    return tuple(p + q for p, q in zip(a, b))


def scale(a, k):
    return tuple(p * k for p in a)


def dot(a, b) -> float:
    return sum(p * q for p, q in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def line_plane(p, d, o, n):
    """The parameter t where p + t d meets the plane (o, n), or None
    when the line is parallel to it."""
    den = dot(d, n)
    if abs(den) < 1e-12:
        return None
    return dot(sub(o, p), n) / den


def ray_triangle(o, d, a, b, c, eps=1e-12):
    """Moller-Trumbore: (t, u, v) where the ray o + t d (t > 0) hits
    triangle a, b, c at a + u (b - a) + v (c - a), or None."""
    e1, e2 = sub(b, a), sub(c, a)
    p = cross(d, e2)
    det = dot(e1, p)
    if abs(det) < eps:
        return None  # the ray is parallel to the triangle
    s = sub(o, a)
    u = dot(s, p) / det
    if u < 0 or u > 1:
        return None
    q = cross(s, e1)
    v = dot(d, q) / det
    if v < 0 or u + v > 1:
        return None
    t = dot(e2, q) / det
    return (t, u, v) if t > eps else None


def cut_triangle(tri, o, n):
    """The segment where a plane cuts a triangle, or None. Vertices
    exactly on the plane count as above it, so that a plane through
    a vertex is handled the same way by every triangle there."""
    d = [dot(sub(p, o), n) for p in tri]
    above = [x >= 0 for x in d]
    if all(above) or not any(above):
        return None
    pts = []
    for i in range(3):
        j = (i + 1) % 3
        if above[i] != above[j]:
            t = d[i] / (d[i] - d[j])
            pts.append(add(tri[i], scale(sub(tri[j], tri[i]), t)))
    return pts[0], pts[1]


def section_length(verts, faces, o, n) -> float:
    """Total length of a mesh's section by a plane."""
    total = 0.0
    for f in faces:
        seg = cut_triangle([verts[i] for i in f], o, n)
        if seg:
            total += math.dist(*seg)
    return total
