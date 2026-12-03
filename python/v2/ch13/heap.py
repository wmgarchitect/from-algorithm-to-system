"""A binary min-heap stored in a Python list."""

from typing import Any


class MinHeap:
    def __init__(self, items: list[Any] | None = None) -> None:
        self._a: list[Any] = list(items or [])
        self.swaps = 0
        for i in range(len(self._a) // 2 - 1, -1, -1):  # bottom-up
            self._sift_down(i)

    def __len__(self) -> int:
        return len(self._a)

    def peek(self) -> Any:
        if not self._a:
            raise IndexError("peek at an empty heap")
        return self._a[0]

    def push(self, item: Any) -> None:
        self._a.append(item)  # the next free place in the last level
        self._sift_up(len(self._a) - 1)

    def pop(self) -> Any:
        if not self._a:
            raise IndexError("pop from an empty heap")
        a = self._a
        a[0], a[-1] = a[-1], a[0]  # the last leaf goes to the root
        smallest = a.pop()
        if a:
            self._sift_down(0)
        return smallest

    def _sift_up(self, i: int) -> None:
        a = self._a
        while i > 0:
            parent = (i - 1) // 2
            if a[parent] <= a[i]:
                return
            a[parent], a[i] = a[i], a[parent]
            self.swaps += 1
            i = parent

    def _sift_down(self, i: int) -> None:
        a, n = self._a, len(self._a)
        while True:
            left, right, smallest = 2 * i + 1, 2 * i + 2, i
            if left < n and a[left] < a[smallest]:
                smallest = left
            if right < n and a[right] < a[smallest]:
                smallest = right
            if smallest == i:
                return
            a[i], a[smallest] = a[smallest], a[i]
            self.swaps += 1
            i = smallest

    def as_list(self) -> list[Any]:
        return list(self._a)
