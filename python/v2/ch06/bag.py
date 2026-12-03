"""The bag: insert, and go through everything, in no promised order."""

from collections.abc import Iterator
from typing import Any

from linked_list import LinkedList


class Bag:
    """A bag on a singly linked list: O(1) insert at the head."""

    def __init__(self) -> None:
        self._items = LinkedList()

    def insert(self, item: Any) -> None:
        self._items.add_first(item)

    def __iter__(self) -> Iterator[Any]:
        return iter(self._items)


class ListBag:
    """The same contract on a Python list: O(1) amortized insert."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def insert(self, item: Any) -> None:
        self._items.append(item)

    def __iter__(self) -> Iterator[Any]:
        return iter(list(self._items))
