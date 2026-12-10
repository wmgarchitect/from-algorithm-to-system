import math

from curves import nurbs_point, sample_lengths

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
END = knots[-1]


def edge(u):
    return nurbs_point(ctrl, w, p, knots, u)


def next_at_chord(u: float, chord: float) -> float | None:
    """The first parameter after u whose point is `chord` away."""
    a, b = u, END
    if math.dist(edge(u), edge(b)) < chord:
        return None
    for _ in range(60):  # bisection: 60 halvings is plenty
        mid = (a + b) / 2
        if math.dist(edge(u), edge(mid)) < chord:
            a = mid
        else:
            b = mid
    return b


WIDTH = 1.5  # flat glass panels, 1.500 m wide
us = [0.0]
while (nxt := next_at_chord(us[-1], WIDTH)) is not None:
    us.append(nxt)
pts = [edge(u) for u in us]
widths = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
rest = math.dist(pts[-1], edge(END))
print(
    f"{len(widths)} panels of {min(widths):.4f} to {max(widths):.4f} m"
)
print(f"closing panel: {rest:.3f} m")

_, lengths = sample_lengths(edge, 0, END)
print(
    f"arc length {lengths[-1]:.3f} m, panel widths sum "
    f"{sum(widths) + rest:.3f} m"
)
