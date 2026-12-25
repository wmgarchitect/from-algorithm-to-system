"""Narrow phase: do two meshes really intersect? An edge of one
that passes through a triangle of the other settles it, with the
ray and triangle test of chapter 4.10."""

EPS = 1e-9


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def pierces(p, q, a, b, c):
    """The point where segment pq passes through triangle abc, or
    None. Moller and Trumbore's method."""
    d, e1, e2 = _sub(q, p), _sub(b, a), _sub(c, a)
    h = _cross(d, e2)
    det = _dot(e1, h)
    if abs(det) < EPS:
        return None
    s = _sub(p, a)
    u = _dot(s, h) / det
    if u < 0.0 or u > 1.0:
        return None
    g = _cross(s, e1)
    v = _dot(d, g) / det
    if v < 0.0 or u + v > 1.0:
        return None
    t = _dot(e2, g) / det
    if t < 0.0 or t > 1.0:
        return None
    return (p[0] + t * d[0], p[1] + t * d[1], p[2] + t * d[2])


def edges(mesh):
    seen = set()
    for i, j, k in mesh.triangles:
        for a, b in ((i, j), (j, k), (k, i)):
            seen.add((min(a, b), max(a, b)))
    return [(mesh.points[a], mesh.points[b]) for a, b in sorted(seen)]


def _crossings(one, other):
    for p, q in edges(one):
        for i, j, k in other.triangles:
            hit = pierces(
                p, q, other.points[i], other.points[j], other.points[k]
            )
            if hit:
                yield hit


def inside(point, mesh) -> bool:
    """Is the point inside the closed mesh? A ray in a direction
    unlikely to graze anything; an odd number of crossings is in."""
    far = (point[0] + 1e3, point[1] + 1.23e2, point[2] + 4.56e2)
    hits = 0
    for i, j, k in mesh.triangles:
        if pierces(
            point, far, mesh.points[i], mesh.points[j], mesh.points[k]
        ):
            hits += 1
    return hits % 2 == 1


def clash_point(a, b):
    """A point where the two meshes intersect, or None. The mean of
    the edge crossings; when one mesh lies wholly inside the other,
    its first point."""
    hits = list(_crossings(a, b)) + list(_crossings(b, a))
    if hits:
        return tuple(
            sum(h[k] for h in hits) / len(hits) for k in range(3)
        )
    if inside(a.points[0], b):
        return a.points[0]
    if inside(b.points[0], a):
        return b.points[0]
    return None
