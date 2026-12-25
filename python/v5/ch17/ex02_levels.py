"""Lists of lists, and which level a node works at."""

from lacing import at_level, depth

by_storey = [["D-01", "D-02", "D-03"], ["D-08", "D-09"]]
print("depth:", depth(by_storey), depth(by_storey[0]), depth("D-01"))
print("count at level 3:", at_level(len, by_storey, 3))
print("count at level 2:", at_level(len, by_storey, 2))
print("count at level 1:", at_level(len, by_storey, 1))
print("first at level 2:", at_level(lambda x: x[0], by_storey, 2))
print(
    "sorted at level 2:",
    at_level(lambda x: sorted(x, reverse=True), by_storey, 2),
)
