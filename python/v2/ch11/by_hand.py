"""By hand: predict every line this script prints, then run it."""

from bst import BST

t = BST()
for k in [50, 30, 70, 20, 40, 60, 80]:
    t.insert(k)
print(t.path(65), t.floor(65), t.ceiling(65))
t.delete(30)
print(list(t), t.root.left.key)
t.insert(45)
print(t.height(), len(t))
