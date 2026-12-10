"""Scalar and vector fields in the plane (chapter 4.12).

A field is a function of a point (x, y): a number for a scalar
field, a vector for a vector field.
"""

import math


def point_attractor(cx, cy, reach):
    """1 at the point, falling linearly to 0 at distance reach."""

    def f(x, y):
        return max(0.0, 1 - math.hypot(x - cx, y - cy) / reach)

    return f


def segment_distance(x, y, a, b) -> float:
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    t = ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)
    t = min(1.0, max(0.0, t))
    return math.hypot(x - ax - t * dx, y - ay - t * dy)


# signed distance fields: negative inside, zero on the edge
def sd_circle(cx, cy, r):
    return lambda x, y: math.hypot(x - cx, y - cy) - r


def sd_box(cx, cy, hw, hh):
    def f(x, y):
        qx, qy = abs(x - cx) - hw, abs(y - cy) - hh
        outside = math.hypot(max(qx, 0.0), max(qy, 0.0))
        return outside + min(max(qx, qy), 0.0)

    return f


def union(f, g):
    return lambda x, y: min(f(x, y), g(x, y))


def difference(f, g):
    return lambda x, y: max(f(x, y), -g(x, y))


def smooth_union(f, g, k):
    """Blend two shapes over a distance of about k."""

    def h(x, y):
        a, b = f(x, y), g(x, y)
        t = max(0.0, min(1.0, 0.5 + 0.5 * (b - a) / k))
        return b + (a - b) * t - k * t * (1 - t)

    return h


def gradient(f, x, y, h=1e-5):
    return (
        (f(x + h, y) - f(x - h, y)) / (2 * h),
        (f(x, y + h) - f(x, y - h)) / (2 * h),
    )


def sample(f, x0, y0, x1, y1, nx, ny):
    """Values at (nx + 1) x (ny + 1) grid points, rows by y."""
    return [
        [
            f(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny)
            for i in range(nx + 1)
        ]
        for j in range(ny + 1)
    ]
