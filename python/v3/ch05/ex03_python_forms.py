"""The same work in Python's own forms."""

from collections import Counter
from functools import reduce

from spaces import SPACES


def has_area(space):
    return space["area"] is not None


def area_of(space):
    return space["area"]


measured = list(filter(has_area, SPACES))
areas = list(map(area_of, measured))
print(areas, reduce(lambda a, b: a + b, areas, 0))

areas = [s["area"] for s in SPACES if s["area"] is not None]
print(areas, sum(areas))

print(sum(s["area"] for s in SPACES if has_area(s)))
print(max(measured, key=area_of)["name"])
print(any(s["area"] is None for s in SPACES))
print(Counter(s["storey"] for s in SPACES))

lazy = filter(has_area, SPACES)
print(len(list(lazy)), len(list(lazy)))
