"""Predict every line before you run it."""

from opt import clip, dominates, nondominated

print(dominates((1, 2), (2, 2)), dominates((2, 2), (2, 2)))
print(dominates((1, 3), (2, 2)), dominates((2, 2), (1, 3)))
print(nondominated([(1, 3), (2, 2), (3, 1), (3, 3), (2, 2)]))
print(clip(12, 0, 10), clip(-1, 0, 10))
