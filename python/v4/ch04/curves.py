"""Bezier, B-spline and NURBS curves from first principles (4.4).

Points are tuples. Knot vectors are full: for n + 1 control points
and degree p there are n + p + 2 knots, the first and last p + 1
repeated (clamped) so that the curve starts and ends on the
control polygon.
"""

import math


def lerp(a, b, t: float):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def de_casteljau(ctrl, t: float):
    """A Bezier curve's point: repeated linear interpolation."""
    pts = [tuple(map(float, p)) for p in ctrl]
    while len(pts) > 1:
        pts = [lerp(a, b, t) for a, b in zip(pts, pts[1:])]
    return pts[0]


def basis(i: int, p: int, u: float, knots) -> float:
    """N(i, p) at u by the Cox-de Boor recursion: clear, slow."""
    if p == 0:
        return 1.0 if knots[i] <= u < knots[i + 1] else 0.0
    left = right = 0.0
    if knots[i + p] > knots[i]:
        w = (u - knots[i]) / (knots[i + p] - knots[i])
        left = w * basis(i, p - 1, u, knots)
    if knots[i + p + 1] > knots[i + 1]:
        w = (knots[i + p + 1] - u) / (knots[i + p + 1] - knots[i + 1])
        right = w * basis(i + 1, p - 1, u, knots)
    return left + right


def nurbs_point(ctrl, weights, p: int, knots, u: float):
    """The point at u. Weights of 1 give a plain B-spline."""
    if u >= knots[-1]:  # half-open spans: the end needs its own case
        return tuple(map(float, ctrl[-1]))
    num = [0.0, 0.0, 0.0]
    den = 0.0
    for i, (c, w) in enumerate(zip(ctrl, weights)):
        b = basis(i, p, u, knots) * w
        if b:
            num = [s + b * x for s, x in zip(num, c)]
            den += b
    return tuple(s / den for s in num)


def derivatives(f, u: float, h: float = 1e-5):
    """First and second derivative of f at u, by central differences."""
    a, b, c = f(u - h), f(u), f(u + h)
    d1 = tuple((z - x) / (2 * h) for x, z in zip(a, c))
    d2 = tuple((x - 2 * y + z) / (h * h) for x, y, z in zip(a, b, c))
    return d1, d2


def curvature(f, u: float) -> float:
    """|c' x c''| / |c'|^3: one over the radius of the bend at u."""
    d1, d2 = derivatives(f, u)
    cx = (
        d1[1] * d2[2] - d1[2] * d2[1],
        d1[2] * d2[0] - d1[0] * d2[2],
        d1[0] * d2[1] - d1[1] * d2[0],
    )
    return math.hypot(*cx) / math.hypot(*d1) ** 3


def sample_lengths(f, a: float, b: float, n: int = 2000):
    """Parameters and cumulative polyline lengths, n segments."""
    us = [a + (b - a) * k / n for k in range(n + 1)]
    pts = [f(u) for u in us]
    total, out = 0.0, [0.0]
    for p, q in zip(pts, pts[1:]):
        total += math.dist(p, q)
        out.append(total)
    return us, out
