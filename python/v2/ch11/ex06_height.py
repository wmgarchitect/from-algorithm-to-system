"""The same 1,023 keys, inserted in two orders."""

import random

from bst import BST

keys = list(range(1023))
shuffled = random.Random(11).sample(keys, len(keys))

for name, order in [("shuffled", shuffled), ("sorted", keys)]:
    t = BST()
    for k in order:
        t.insert(k)
    looks = sum(len(t.path(k)) for k in keys) / len(keys)
    print(
        f"{name:9} height {t.height():5}, average search {looks:7.1f}"
    )
