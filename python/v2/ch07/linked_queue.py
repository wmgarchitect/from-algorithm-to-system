"""A queue on a singly linked list with a reference to the rear."""

from typing import Any


class _Node:
    def __init__(self, data: Any) -> None:
        self.data = data
        self.next: _Node | None = None


class LinkedQueue:
    def __init__(self) -> None:
        self._front: _Node | None = None
        self._rear: _Node | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def enqueue(self, item: Any) -> None:
        node = _Node(item)
        if self._rear is None:
            self._front = node
        else:
            self._rear.next = node
        self._rear = node
        self._size += 1

    def dequeue(self) -> Any:
        if self._front is None:
            raise IndexError("dequeue from an empty queue")
        item = self._front.data
        self._front = self._front.next
        if self._front is None:
            self._rear = None  # the last node has left
        self._size -= 1
        return item
