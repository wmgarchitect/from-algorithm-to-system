import math

from panels import grid


def edges(p):
    """Four sides and two diagonals in the panel's own order, mm."""
    pairs = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3))
    return tuple(round(math.dist(p[i], p[j]) * 1000) for i, j in pairs)


def dome(u, v):  # a dome of revolution, radius 12 m
    t, f = 2 * math.pi * u, 0.5 * math.pi * (0.15 + 0.75 * v)
    return (
        12 * math.cos(f) * math.cos(t),
        12 * math.cos(f) * math.sin(t),
        12 * math.sin(f),
    )


def blob(u, v):  # the same dome, pushed out of round
    x, y, z = dome(u, v)
    s = 1 + 0.12 * math.sin(3 * 2 * math.pi * u) * math.sin(math.pi * v)
    return (x * s, y * s, z * (1 + 0.1 * u))


for name, surface in (("dome", dome), ("blob", blob)):
    panels = grid(surface, 36, 8)
    kinds = len({edges(p) for p in panels})
    print(f"{name}: {len(panels)} panels, {kinds} different shapes")
