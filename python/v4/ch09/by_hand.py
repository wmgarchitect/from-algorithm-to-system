"""Predict every line before you run it."""

from spatial import KDTree, overlaps

tree = KDTree.build([(0, 0), (4, 0), (2, 3), (5, 5)])
print(tree.root.index, tree.root.axis)
i, d = tree.nearest((4.5, 4.4))
print(i, round(d, 3))
print(overlaps(((0, 0), (2, 2)), ((2, 2), (3, 3))))
print(overlaps(((0, 0), (2, 2)), ((2.1, 0), (3, 1))))
