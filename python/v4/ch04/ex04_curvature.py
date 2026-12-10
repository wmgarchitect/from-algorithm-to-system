import math

from curves import curvature, nurbs_point

# a curved glass edge in plan: clamped cubic B-spline, metres
p = 3
ctrl = [
    (0, 0, 0),
    (4, 0, 0),
    (7, 2, 0),
    (8, 6, 0),
    (12, 7, 0),
    (16, 7, 0),
]
knots = [0, 0, 0, 0, 1, 2, 3, 3, 3, 3]
w = [1] * len(ctrl)


def edge(u):
    return nurbs_point(ctrl, w, p, knots, u)


us = [3 * k / 300 for k in range(1, 300)]
ks = [curvature(edge, u) for u in us]
k_max = max(ks)
u_at = us[ks.index(k_max)]
x, y, _ = edge(u_at)
print(f"tightest bend at u = {u_at:.2f}, near ({x:.2f}, {y:.2f})")
print(f"radius there: {1 / k_max:.2f} m")


def circle(u):
    return (5 * math.cos(u), 5 * math.sin(u), 0.0)


print(f"check, circle of radius 5: {1 / curvature(circle, 1.0):.4f} m")
