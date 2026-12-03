"""A right rotation: the shape changes, the order does not."""

from avl import Node, rotate_right, update


def show(n: Node | None) -> str:
    if n is None:
        return "."
    if n.left is None and n.right is None:
        return str(n.key)
    return f"({show(n.left)} {n.key} {show(n.right)})"


def inorder(n: Node | None) -> list[int]:
    return (
        []
        if n is None
        else inorder(n.left) + [n.key] + inorder(n.right)
    )


if __name__ == "__main__":
    y, x, z = Node(30), Node(20), Node(10)  # a chain leaning left
    x.left = z
    y.left = x
    update(z)
    update(x)
    update(y)
    print(show(y), "height", y.height, inorder(y))

    top = rotate_right(y)
    print(show(top), "height", top.height, inorder(top))
