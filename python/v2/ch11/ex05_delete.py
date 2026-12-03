"""Three deletions: a leaf, a node with one child, a node with two."""

from bst import BST

t = BST()
for w in [1200, 600, 1500, 450, 900, 1350, 1800, 750]:
    t.insert(w)

for gone in [450, 900, 1200]:
    t.delete(gone)
    print(f"delete {gone:4}: root {t.root.key}, in order {list(t)}")
