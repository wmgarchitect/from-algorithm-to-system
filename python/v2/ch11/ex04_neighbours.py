"""Neighbours in a sorted structure: floor and ceiling."""

from bst import BST

stock = BST()
for w in [1200, 600, 1500, 450, 900, 1350, 1800, 750]:
    stock.insert(w)

for need in [700, 900, 1250, 2000, 400]:
    print(
        f"need {need:4}: ceiling {stock.ceiling(need)}, "
        f"floor {stock.floor(need)}"
    )
