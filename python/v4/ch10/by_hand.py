"""Predict every line before you run it."""

from isect import cut_triangle, line_plane, ray_triangle

print(line_plane((0, 0, 5), (0, 0, -1), (0, 0, 0), (0, 0, 1)))
print(line_plane((0, 0, 5), (0, 0, 1), (0, 0, 0), (0, 0, 1)))
tri = ((0, 0, 0), (1, 0, 0), (0, 1, 0))
print(ray_triangle((0.2, 0.2, 1), (0, 0, -1), *tri))
print(ray_triangle((0.8, 0.8, 1), (0, 0, -1), *tri))
print(
    cut_triangle(
        ((0, 0, 0), (2, 0, 0), (0, 0, 2)), (0, 0, 1), (0, 0, 1)
    )
)
