"""Predict every line before you run it."""

from relax import spring_forces


def show(forces):
    return [[round(c, 3) + 0.0 for c in f] for f in forces]


pts = [(0, 0, 0), (3, 4, 0)]
print(show(spring_forces(pts, [(0, 1, 2.0, 5.0)])))
print(show(spring_forces(pts, [(0, 1, 2.0, 4.0)])))
print(show(spring_forces(pts, [(0, 1, 2.0, 6.0)])))
