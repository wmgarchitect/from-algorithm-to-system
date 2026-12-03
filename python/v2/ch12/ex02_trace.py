"""Six insertions into an AVL tree, with every rotation reported."""

import avl
from ex01_rotation import show

calls: list[str] = []


def traced(rotate):  # wrap a rotation so that it reports itself
    def wrapper(node: avl.Node) -> avl.Node:
        calls.append(f"{rotate.__name__}({node.key})")
        return rotate(node)

    return wrapper


avl.rotate_left = traced(avl.rotate_left)
avl.rotate_right = traced(avl.rotate_right)

tree = avl.AVLTree()
for key in [10, 20, 30, 40, 50, 25]:
    calls.clear()
    tree.insert(key)
    line = f"insert {key}: {show(tree.root):28} {', '.join(calls)}"
    print(line.rstrip())
