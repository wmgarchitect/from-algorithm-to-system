"""Transform, select, combine: the three tools at work."""

from loops import my_filter, my_map, my_reduce
from spaces import SPACES


def has_area(space):
    return space["area"] is not None


print(my_map(SPACES, lambda s: s["area"]))
measured = my_filter(SPACES, has_area)
print(my_map(measured, lambda s: s["name"]))
areas = my_map(measured, lambda s: s["area"])
print(my_reduce(areas, 0, lambda a, b: a + b))
print(my_reduce(areas, areas[0], max))
