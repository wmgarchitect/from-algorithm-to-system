import math

import rhino3dm

from curves import nurbs_point

# Rhino's own NURBS circle, radius 5: read its definition
circle = rhino3dm.Circle(rhino3dm.Point3d(0, 0, 0), 5.0).ToNurbsCurve()
pts = circle.Points
loc = [pts[i].Location for i in range(len(pts))]  # X, Y are x*w, y*w
ctrl = [(p.X, p.Y, p.Z) for p in loc]
weights = [pts[i].Weight for i in range(len(pts))]
inner = [circle.Knots[i] for i in range(len(circle.Knots))]
knots = [inner[0]] + inner + [inner[-1]]  # add the two outer knots
print(
    "degree", circle.Degree, "| weights", [round(w, 4) for w in weights]
)

us = [2 * math.pi * k / 400 for k in range(401)]
ours = [nurbs_point(ctrl, weights, 2, knots, u) for u in us]
radius_error = max(abs(math.hypot(x, y) - 5) for x, y, _ in ours)
print("rational: radius right to 1e-12 m:", radius_error < 1e-12)

flat = [nurbs_point(ctrl, [1] * 9, 2, knots, u) for u in us]
worst = max(abs(math.hypot(x, y) - 5) for x, y, _ in flat)
print(f"weights all 1: worst radius error {worst * 1000:.0f} mm")

theirs = [circle.PointAt(u) for u in us]
gap = max(math.dist(a, (b.X, b.Y, b.Z)) for a, b in zip(ours, theirs))
print("same points as Rhino's openNURBS, to 1e-12 m:", gap < 1e-12)
