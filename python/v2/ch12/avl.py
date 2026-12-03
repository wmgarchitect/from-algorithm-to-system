"""An AVL tree: a binary search tree that rebalances on insertion."""

from collections.abc import Iterator
from typing import Any


class Node:
    def __init__(self, key: Any) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1  # levels in the subtree rooted here


def h(node: Node | None) -> int:
    return node.height if node else 0


def update(node: Node) -> None:
    node.height = 1 + max(h(node.left), h(node.right))


def balance(node: Node) -> int:
    return h(node.left) - h(node.right)  # > 1: left-heavy


def rotate_right(y: Node) -> Node:
    x = y.left
    assert x is not None
    y.left = x.right  # x's right subtree moves under y
    x.right = y
    update(y)  # y is now below x: update it first
    update(x)
    return x


def rotate_left(x: Node) -> Node:
    y = x.right
    assert y is not None
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    return y


def rebalance(node: Node) -> Node:
    update(node)
    b = balance(node)
    if b > 1:  # left-heavy
        assert node.left is not None
        if balance(node.left) < 0:  # left-right: straighten first
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if b < -1:  # right-heavy
        assert node.right is not None
        if balance(node.right) > 0:  # right-left: straighten first
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


class AVLTree:
    def __init__(self) -> None:
        self.root: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, key: Any) -> None:
        self.root = self._insert(self.root, key)

    def _insert(self, node: Node | None, key: Any) -> Node:
        if node is None:
            self._size += 1
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node  # already present
        return rebalance(node)  # on the way back up, every ancestor

    def __contains__(self, key: Any) -> bool:
        node = self.root
        while node is not None and node.key != key:
            node = node.left if key < node.key else node.right
        return node is not None

    def __iter__(self) -> Iterator[Any]:
        stack: list[Node] = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key
            node = node.right

    def height(self) -> int:
        return h(self.root)

    def in_range(self, lo: Any, hi: Any) -> list[Any]:
        """Keys with lo <= key <= hi, in order, skipping subtrees."""
        out: list[Any] = []
        stack: list[Node] = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left if lo < node.key else None
            node = stack.pop()
            if node.key > hi:
                break
            if node.key >= lo:
                out.append(node.key)
            node = node.right
        return out
