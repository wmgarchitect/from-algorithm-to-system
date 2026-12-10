"""Plane polygons: area, containment, hulls, clipping (4.7).

A polygon is a list of (x, y) vertices, closed implicitly: the last
vertex joins the first. Anticlockwise polygons have positive area.
"""


def signed_area(pts) -> float:
    """Shoelace formula; subtract the first point first (4.3)."""
    x0, y0 = pts[0]
    s = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    return s / 2


def centroid(pts):
    """Centre of area of a simple polygon."""
    x0, y0 = pts[0]
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        x1, y1, x2, y2 = x1 - x0, y1 - y0, x2 - x0, y2 - y0
        c = x1 * y2 - x2 * y1
        a += c
        cx += (x1 + x2) * c
        cy += (y1 + y2) * c
    return (x0 + cx / (3 * a), y0 + cy / (3 * a))


def cross(o, a, b) -> float:
    """Orientation of o -> a -> b: > 0 left turn, < 0 right turn."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def crossings(p, pts) -> int:
    """How many edges a ray from p towards +x crosses. Each edge
    counts its lower end but not its upper end (half-open), so a
    ray through a vertex is counted once, not twice."""
    x, y = p
    n = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        if (y1 <= y) != (y2 <= y):
            t = (y - y1) / (y2 - y1)
            if x1 + t * (x2 - x1) > x:
                n += 1
    return n


def winding(p, pts) -> int:
    """How many times the polygon winds round p, anticlockwise +."""
    w = 0
    for a, b in zip(pts, pts[1:] + pts[:1]):
        if a[1] <= p[1] < b[1] and cross(a, b, p) > 0:
            w += 1
        elif b[1] <= p[1] < a[1] and cross(a, b, p) < 0:
            w -= 1
    return w


def convex_hull(points):
    """Andrew's monotone chain: anticlockwise, no collinear points."""
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower: list = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def clip(subject, window):
    """Sutherland-Hodgman: the part of subject inside a convex,
    anticlockwise window."""
    out = list(subject)
    for a, b in zip(window, window[1:] + window[:1]):
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            pin, qin = cross(a, b, p) >= 0, cross(a, b, q) >= 0
            if pin:
                out.append(p)
            if pin != qin:
                dp, dq = cross(a, b, p), cross(a, b, q)
                t = dp / (dp - dq)
                out.append(
                    (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
                )
        if not out:
            return []
    return out
