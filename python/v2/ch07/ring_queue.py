"""A queue in a fixed array used as a ring: a circular buffer."""

from typing import Any


class RingQueue:
    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._cells: list[Any] = [None] * capacity
        self._front = 0  # cell of the next item to leave
        self._rear = 0  # next free cell
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == len(self._cells)

    def enqueue(self, item: Any) -> None:
        if self.is_full():
            raise IndexError("queue is full")
        self._cells[self._rear] = item
        self._rear = (self._rear + 1) % len(self._cells)
        self._size += 1

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        item = self._cells[self._front]
        self._cells[self._front] = None  # release the item
        self._front = (self._front + 1) % len(self._cells)
        self._size -= 1
        return item

    def show(self) -> None:
        print(
            self._cells,
            "front",
            self._front,
            "rear",
            self._rear,
            "size",
            self._size,
        )
