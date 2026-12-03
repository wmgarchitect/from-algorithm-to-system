"""By hand: predict every line this script prints, then run it."""

from knn import classify, min_max, nearest, scale

data = [(0, 0), (1, 0), (0, 3), (5, 5)]
labels = ["a", "a", "b", "b"]
print(nearest(data, (0, 1), 2), classify(data, labels, (0, 1), 3))
ranges = min_max(data)
print(ranges, scale((5, 0), ranges))
print(
    classify(data, labels, (4, 4), 1), classify(data, labels, (4, 4), 3)
)
