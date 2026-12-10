"""Triangulation and Voronoi cells in the plane (chapter 4.8).

Points are (x, y) tuples. Polygons are anticlockwise lists.
"""

import math
from itertools import combinations


def cross(o, a, b) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def area(pts) -> float:
    return (
        sum(cross(pts[0], a, b) for a, b in zip(pts[1:], pts[2:])) / 2
    )


def ear_clip(poly) -> list[tuple[int, int, int]]:
    """Triangulate a simple anticlockwise polygon by cutting ears:
    a corner whose triangle turns left and holds no other vertex."""
    idx = list(range(len(poly)))
    tris = []
    while len(idx) > 3:
        for k in range(len(idx)):
            i, j, m = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = poly[i], poly[j], poly[m]
            if cross(a, b, c) <= 0:
                continue  # a reflex corner is not an ear
            if any(
                cross(a, b, poly[t]) >= 0
                and cross(b, c, poly[t]) >= 0
                and cross(c, a, poly[t]) >= 0
                for t in idx
                if t not in (i, j, m)
            ):
                continue
            tris.append((i, j, m))
            idx.pop(k)
            break
        else:
            raise ValueError("no ear found: is the polygon simple?")
    tris.append(tuple(idx))
    return tris


def circumcircle(a, b, c):
    """Centre and radius of the circle through three points."""
    d = 2 * cross(a, b, c)
    ax, ay = a[0] - c[0], a[1] - c[1]
    bx, by = b[0] - c[0], b[1] - c[1]
    ux = ((ax * ax + ay * ay) * by - (bx * bx + by * by) * ay) / d
    uy = ((bx * bx + by * by) * ax - (ax * ax + ay * ay) * bx) / d
    centre = (c[0] + ux, c[1] + uy)
    return centre, math.dist(centre, a)


def in_circle(a, b, c, d) -> float:
    """> 0 when d is inside the circle through a, b, c (taken
    anticlockwise), < 0 outside, 0 on it."""
    rows = [(p[0] - d[0], p[1] - d[1]) for p in (a, b, c)]
    m = [(x, y, x * x + y * y) for x, y in rows]
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def delaunay_brute(pts) -> list[tuple[int, int, int]]:
    """Every anticlockwise triangle whose circumcircle is empty.
    O(n^4): only for checking faster methods on small inputs."""
    out = []
    for i, j, k in combinations(range(len(pts)), 3):
        if cross(pts[i], pts[j], pts[k]) < 0:
            j, k = k, j
        if cross(pts[i], pts[j], pts[k]) == 0:
            continue
        if all(
            in_circle(pts[i], pts[j], pts[k], pts[t]) <= 0
            for t in range(len(pts))
            if t not in (i, j, k)
        ):
            out.append((i, j, k))
    return out


def clip_half_plane(poly, a, b):
    """The part of a convex polygon to the left of the line a -> b."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        dp, dq = cross(a, b, p), cross(a, b, q)
        if dp >= 0:
            out.append(p)
        if (dp >= 0) != (dq >= 0):
            t = dp / (dp - dq)
            out.append(
                (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
            )
    return out


def voronoi_cell(site, others, box):
    """Points of the convex box closer to site than to any other."""
    cell = list(box)
    for q in others:
        mx, my = (site[0] + q[0]) / 2, (site[1] + q[1]) / 2
        dx, dy = q[0] - site[0], q[1] - site[1]
        # the bisector, directed so that site is on its left
        cell = clip_half_plane(cell, (mx, my), (mx - dy, my + dx))
        if not cell:
            break
    return cell
