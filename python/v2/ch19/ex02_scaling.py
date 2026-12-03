"""Square metres outvote the rest, until the features are scaled."""

from knn import classify, min_max, nearest, scale
from rooms import ROOMS

data = [f for f, _ in ROOMS]
labels = [lab for _, lab in ROOMS]
big_bath = (10.0, 0, 3, 1)  # a large bathroom: 10 m2, 3 fixtures

raw = nearest(data, big_bath, 3)
print(
    "raw:   ",
    [labels[i] for i in raw],
    "->",
    classify(data, labels, big_bath, 3),
)

ranges = min_max(data)
scaled = [scale(p, ranges) for p in data]
q = scale(big_bath, ranges)
near = nearest(scaled, q, 3)
print(
    "scaled:",
    [labels[i] for i in near],
    "->",
    classify(scaled, labels, q, 3),
)
print("ranges:", [(lo, span) for lo, span in ranges])
