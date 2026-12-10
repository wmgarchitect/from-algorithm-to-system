"""Predict every line before you run it."""

from panels import kmeans_1d, tri_area, warp

flat = [(0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)]
print(warp(*flat))
lifted = [(0, 0, 0), (2, 0, 0), (2, 1, 0.4), (0, 1, 0)]
print(round(warp(*lifted), 3))
print(tri_area((0, 0, 0), (2, 0, 0), (2, 1, 0)))
print(kmeans_1d([1, 2, 3, 10, 11, 12], 2))
print(kmeans_1d([5, 5, 5], 1))
