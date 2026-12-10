"""Predict every line before you run it."""

from tri import circumcircle, cross, in_circle

print(cross((0, 0), (1, 0), (0, 1)), cross((0, 0), (0, 1), (1, 0)))
centre, r = circumcircle((0, 0), (4, 0), (0, 4))
print(centre, round(r * r, 6))
tri = ((0, 0), (4, 0), (0, 4))
print(in_circle(*tri, (1, 1)) > 0, in_circle(*tri, (5, 5)) > 0)
print(in_circle(*tri, (4, 4)))
