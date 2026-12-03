"""A doubly linked list: links both ways, references to both ends."""

from collections.abc import Iterator
from typing import Any


class DNode:
    def __init__(self, data: Any) -> None:
        self.data = data
        self.prev: DNode | None = None
        self.next: DNode | None = None


class DoublyLinkedList:
    def __init__(self) -> None:
        self._head: DNode | None = None
        self._tail: DNode | None = None

    def add_first(self, data: Any) -> None:
        node = DNode(data)
        if self._head is None:
            self._tail = node
        else:
            node.next = self._head
            self._head.prev = node
        self._head = node

    def add_last(self, data: Any) -> None:
        node = DNode(data)
        if self._tail is None:
            self._head = node
        else:
            node.prev = self._tail
            self._tail.next = node
        self._tail = node

    def forward(self) -> Iterator[Any]:
        current = self._head
        while current is not None:
            yield current.data
            current = current.next

    def backward(self) -> Iterator[Any]:
        current = self._tail
        while current is not None:
            yield current.data
            current = current.prev

    def _find(self, target: Any) -> DNode | None:
        current = self._head
        while current is not None:
            if current.data == target:
                return current
            current = current.next
        return None

    def insert_after(self, target: Any, data: Any) -> None:
        node = self._find(target)
        if node is None:
            raise ValueError(f"{target} not in list")
        new_node = DNode(data)
        new_node.prev = node
        new_node.next = node.next
        if node.next is None:
            self._tail = new_node
        else:
            node.next.prev = new_node
        node.next = new_node

    def remove(self, target: Any) -> None:
        node = self._find(target)
        if node is None:
            raise ValueError(f"{target} not in list")
        if node.prev is None:
            self._head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self._tail = node.prev
        else:
            node.next.prev = node.prev

    def extend(self, other: "DoublyLinkedList") -> None:
        if other._head is None:
            return
        if self._tail is None:
            self._head = other._head
        else:
            self._tail.next = other._head
            other._head.prev = self._tail
        self._tail = other._tail
        other._head = None
        other._tail = None
