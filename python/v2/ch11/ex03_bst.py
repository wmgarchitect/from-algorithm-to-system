"""A width index as a binary search tree: build, search, list."""

from bst import BST

widths = BST()
for w in [1200, 600, 1500, 450, 900, 1350, 1800, 750]:
    widths.insert(w)

print(list(widths), len(widths), "keys, height", widths.height())
print("search 750: ", widths.path(750))
print("search 1000:", widths.path(1000), 1000 in widths)
