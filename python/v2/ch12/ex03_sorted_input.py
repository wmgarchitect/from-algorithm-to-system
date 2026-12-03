"""Sorted room numbers: a plain BST against an AVL tree."""

import math
import sys

from avl import AVLTree

sys.path.insert(0, "../ch11")
from bst import BST  # noqa: E402

for n in (15, 1_023, 4_000):
    plain, avl = BST(), AVLTree()
    for room in range(n):  # rooms exported in order
        plain.insert(room)
        avl.insert(room)
    print(
        f"n={n:5}: BST height {plain.height():5}, "
        f"AVL height {avl.height():3}, log2 n = {math.log2(n):5.1f}"
    )
