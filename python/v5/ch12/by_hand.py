"""Predict every line before you run it."""

from bvh import Node, overlap, query
from meshes import Mesh
from narrow import pierces


def box(name, low, high):
    return Mesh(name, "", None, [], [], low, high)


a = box("a", (0, 0, 0), (2, 2, 2))
b = box("b", (2, 0, 0), (4, 2, 2))
c = box("c", (1.99, 0, 0), (4, 2, 2))
print(overlap(a, b), overlap(a, c), overlap(a, c, 0.02))
tree = Node([a, b, c, box("d", (9, 9, 9), (10, 10, 10))])
print(tree.low, tree.high, tree.item is None)
found, tests = [], [0]
query(tree, box("q", (9.5, 9.5, 9.5), (12, 12, 12)), 0.0, found, tests)
print([m.name for m in found], tests[0])
tri = ((0, 0, 1), (4, 0, 1), (0, 4, 1))
print(pierces((1, 1, 0), (1, 1, 2), *tri))
print(
    pierces((1, 1, 0), (1, 1, 0.5), *tri),
    pierces((3, 3, 0), (3, 3, 2), *tri),
)
