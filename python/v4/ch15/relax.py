"""Particles, springs and dynamic relaxation (chapter 4.15).

Points are 3-tuples. A spring is (i, j, stiffness, rest length).
Fixed points never move. The solver steps the particles forward in
time with Verlet integration and damping until they stop moving.
"""

import math


def spring_forces(pts, springs):
    """The force on each point from every spring: Hooke's law,
    stiffness times stretch, along the spring."""
    f = [[0.0, 0.0, 0.0] for _ in pts]
    for i, j, k, rest in springs:
        d = [b - a for a, b in zip(pts[i], pts[j])]
        length = math.sqrt(sum(c * c for c in d))
        if length == 0:
            continue
        t = k * (length - rest) / length  # tension per unit of d
        for a in range(3):
            f[i][a] += t * d[a]
            f[j][a] -= t * d[a]
    return f


def relax(pts, springs, fixed, load, dt=0.02, damping=0.05, iters=5000,
          tol=1e-9):  # fmt: skip
    """Dynamic relaxation: move particles of unit mass under spring
    forces and a constant load per point (a 3-tuple) until the
    largest movement in a step is below tol. Returns (points,
    steps taken)."""
    pts = [list(p) for p in pts]
    prev = [list(p) for p in pts]
    for step in range(1, iters + 1):
        f = spring_forces(pts, springs)
        moved = 0.0
        for n, p in enumerate(pts):
            if n in fixed:
                continue
            new = [
                p[a] + (1 - damping) * (p[a] - prev[n][a])
                + (f[n][a] + load[a]) * dt * dt
                for a in range(3)
            ]  # fmt: skip
            moved = max(
                moved, max(abs(new[a] - p[a]) for a in range(3))
            )
            prev[n], pts[n] = p, new
        if moved < tol:
            return [tuple(p) for p in pts], step
    return [tuple(p) for p in pts], iters
