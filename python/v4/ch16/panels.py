"""Panels on freeform surfaces: warp, splitting, sizes (4.16).

A quad panel is four 3D corners in order round it.
"""

import math


def sub(a, b):
    return tuple(p - q for p, q in zip(a, b))


def dot(a, b) -> float:
    return sum(p * q for p, q in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def warp(a, b, c, d) -> float:
    """Distance between the diagonals a-c and b-d: 0 when flat."""
    n = cross(sub(c, a), sub(d, b))
    size = math.sqrt(dot(n, n))
    return abs(dot(sub(b, a), n)) / size if size > 1e-15 else 0.0


def tri_area(a, b, c) -> float:
    n = cross(sub(b, a), sub(c, a))
    return math.sqrt(dot(n, n)) / 2


def fold_angle(a, b, c, d) -> float:
    """Angle in degrees between the two triangles a-b-c and a-c-d
    that a quad becomes when split along its diagonal a-c."""
    n1, n2 = cross(sub(b, a), sub(c, a)), cross(sub(c, a), sub(d, a))
    cos = dot(n1, n2) / math.sqrt(dot(n1, n1) * dot(n2, n2))
    return math.degrees(math.acos(max(-1.0, min(1.0, cos))))


def grid(surface, nu, nv):
    """Quad panels from a surface function on [0, 1] x [0, 1]."""
    p = [
        [surface(i / nu, j / nv) for j in range(nv + 1)]
        for i in range(nu + 1)
    ]
    return [
        (p[i][j], p[i + 1][j], p[i + 1][j + 1], p[i][j + 1])
        for i in range(nu)
        for j in range(nv)
    ]


def kmeans_1d(values, k, rounds=50):
    """Group numbers into k clusters; returns sorted centres."""
    vals = sorted(values)
    centres = [
        vals[(len(vals) - 1) * i // max(k - 1, 1)] for i in range(k)
    ]
    for _ in range(rounds):
        groups = [[] for _ in centres]
        for v in vals:
            groups[
                min(range(k), key=lambda i: abs(v - centres[i]))
            ].append(v)
        centres = [
            sum(g) / len(g) if g else c for g, c in zip(groups, centres)
        ]
    return sorted(centres)
