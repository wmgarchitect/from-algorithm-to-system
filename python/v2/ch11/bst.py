"""A binary search tree: insert, search, neighbours, delete."""

from collections import deque
from collections.abc import Iterator


class Node:
    def __init__(self, key: float) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None


class BST:
    def __init__(self) -> None:
        self.root: Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, key: float) -> None:
        """Add key; a key already present is not added again."""
        if self.root is None:
            self.root = Node(key)
            self._size = 1
            return
        node = self.root
        while True:
            if key == node.key:
                return
            side = "left" if key < node.key else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(key))
                self._size += 1
                return
            node = child

    def path(self, key: float) -> list[float]:
        """The keys visited while searching for key."""
        visited = []
        node = self.root
        while node is not None:
            visited.append(node.key)
            if key == node.key:
                break
            node = node.left if key < node.key else node.right
        return visited

    def __contains__(self, key: float) -> bool:
        node = self.root
        while node is not None and node.key != key:
            node = node.left if key < node.key else node.right
        return node is not None

    def floor(self, key: float) -> float | None:
        """The largest key <= key, or None."""
        best, node = None, self.root
        while node is not None:
            if node.key == key:
                return key
            if node.key < key:
                best, node = node.key, node.right  # a candidate
            else:
                node = node.left
        return best

    def ceiling(self, key: float) -> float | None:
        """The smallest key >= key, or None."""
        best, node = None, self.root
        while node is not None:
            if node.key == key:
                return key
            if node.key > key:
                best, node = node.key, node.left  # a candidate
            else:
                node = node.right
        return best

    def delete(self, key: float) -> None:
        self.root = self._delete(self.root, key)

    def _delete(self, node: Node | None, key: float) -> Node | None:
        if node is None:
            raise KeyError(key)
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:  # no child, or only a right child
                self._size -= 1
                return node.right
            if node.right is None:  # only a left child
                self._size -= 1
                return node.left
            successor = node.right  # two children: the next key up
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return node

    def __iter__(self) -> Iterator[float]:
        """In-order (left, node, right), with a stack, no recursion."""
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
        """The number of levels, counted breadth first."""
        level = deque([self.root] if self.root else [])
        h = 0
        while level:
            h += 1
            for _ in range(len(level)):
                n = level.popleft()
                level.extend(
                    c for c in (n.left, n.right) if c is not None
                )
        return h
