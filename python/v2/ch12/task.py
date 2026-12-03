"""Chapter 2.12 task: deletion that keeps an AVL tree balanced."""

from typing import Any

from avl import AVLTree, Node


class BalancedIndex(AVLTree):
    def delete(self, key: Any) -> None:
        """Remove key; raise KeyError if absent.

        After every deletion each node's stored height must be right
        and every node must have a balance between -1 and 1.
        """
        raise NotImplementedError("Chapter 2.12 task")


__all__ = ["BalancedIndex", "Node"]
