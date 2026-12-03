"""By hand: predict every line this script prints, then run it."""

from avl import AVLTree, balance

t = AVLTree()
for k in [3, 2, 1]:
    t.insert(k)
print(t.root.key, t.height())
for k in [4, 5]:
    t.insert(k)
print(list(t), t.root.key, t.root.right.key, t.height())
t.insert(6)
print(t.root.key, balance(t.root), t.in_range(2, 4))
