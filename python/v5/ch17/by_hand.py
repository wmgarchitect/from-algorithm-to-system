"""Predict every line before you run it."""

from hardware import by_key, by_position, plan
from lacing import at_level, cross, depth, longest, shortest

print(shortest(max, [1, 5, 3], [4, 2]), longest(max, [1, 5, 3], [4, 2]))
grid = cross(lambda r, c: r + c, ["A", "B"], ["1", "2", "3"])
print(len(grid), len(grid[0]), grid[1][0], depth(grid))
print(at_level(len, grid, 2), at_level(len, grid, 3))
print(by_position(["x", "y", "z"], [1, 2]))
print(by_key(["x", "y"], {"y": 2, "w": 9}))
print(plan([(1, "x", None), (2, "y", 2)], {"x": 1, "y": 2}))
