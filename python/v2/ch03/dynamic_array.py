"""A dynamic array: a fixed array plus a policy for moving."""

from collections.abc import Iterator


class DynamicArray:
    def __init__(self, capacity: int = 1) -> None:
        self._cells: list[object] = [None] * capacity
        self._size = 0
        self.copies = 0  # for this chapter: elements moved so far

    def __len__(self) -> int:
        return self._size

    def capacity(self) -> int:
        return len(self._cells)

    def __getitem__(self, index: int) -> object:
        if not 0 <= index < self._size:
            raise IndexError("no element at this index")
        return self._cells[index]

    def __iter__(self) -> Iterator[object]:
        for i in range(self._size):
            yield self._cells[i]

    def _resize(self, new_capacity: int) -> None:
        new_cells: list[object] = [None] * new_capacity
        for i in range(self._size):
            new_cells[i] = self._cells[i]
        self._cells = new_cells
        self.copies += self._size

    def append(self, value: object) -> None:
        if self._size == len(self._cells):
            self._resize(2 * len(self._cells))
        self._cells[self._size] = value
        self._size += 1

    def remove(self, value: object) -> None:
        """Remove the first occurrence, keeping the order."""
        for i in range(self._size):
            if self._cells[i] == value:
                break
        else:
            raise ValueError("value not found")
        for j in range(i, self._size - 1):
            self._cells[j] = self._cells[j + 1]
        self._size -= 1
        self._cells[self._size] = None
        cap = len(self._cells)
        if cap > 1 and self._size <= cap // 4:
            self._resize(cap // 2)
