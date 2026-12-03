"""A sorted array: a fixed array that keeps its elements in order."""

from collections.abc import Iterator


class SortedArray:
    def __init__(self, capacity: int) -> None:
        self._cells: list[int] = [0] * capacity
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[int]:
        for i in range(self._size):
            yield self._cells[i]

    def add(self, value: int) -> None:
        """Shift larger elements right, then place the value: O(n)."""
        if self._size == len(self._cells):
            raise ValueError("array is full")
        i = self._size  # the empty cell
        while i > 0 and self._cells[i - 1] > value:
            self._cells[i] = self._cells[i - 1]
            i -= 1
        self._cells[i] = value
        self._size += 1

    def find(self, target: int) -> int | None:
        """Binary search: O(log n)."""
        low, high = 0, self._size - 1
        while low <= high:
            mid = (low + high) // 2
            if self._cells[mid] == target:
                return mid
            if self._cells[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return None

    def remove(self, value: int) -> None:
        """Find, then shift the later elements left: O(n)."""
        i = self.find(value)
        if i is None:
            raise ValueError("value not found")
        for j in range(i, self._size - 1):
            self._cells[j] = self._cells[j + 1]
        self._size -= 1
