"""A fixed array: cells reserved once, filled from the left."""

from collections.abc import Callable, Iterator


class FixedArray:
    def __init__(self, capacity: int) -> None:
        self._cells: list[object] = [None] * capacity
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def add(self, value: object) -> None:
        if self._size == len(self._cells):
            raise ValueError("array is full")
        self._cells[self._size] = value
        self._size += 1

    def remove_at(self, index: int) -> None:
        """Remove by moving the last element into the gap: O(1)."""
        if not 0 <= index < self._size:
            raise IndexError("no element at this index")
        last = self._size - 1
        self._cells[index] = self._cells[last]
        self._cells[last] = None  # let go of the old reference
        self._size -= 1

    def index_of(self, target: object) -> int | None:
        for i in range(self._size):
            if self._cells[i] == target:
                return i
        return None

    def __iter__(self) -> Iterator[object]:
        for i in range(self._size):
            yield self._cells[i]

    def for_each(self, action: Callable[[object], None]) -> None:
        for value in self:
            action(value)
