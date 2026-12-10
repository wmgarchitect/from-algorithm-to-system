"""Predict every line before you run it."""

from mesh import check, euler

tri = [(0, 1, 2)]
print(euler(tri))
print(check(tri)["naked"])
tet = [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)]
print(euler(tet), check(tet))
print(check(tet + [(0, 1, 3)])["non-manifold"])
