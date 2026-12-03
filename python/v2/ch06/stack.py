"""The stack: last in, first out, on two different structures."""

from typing import Any

from linked_list import LinkedList


class Stack:
    """A stack on a singly linked list: the top is the head."""

    def __init__(self) -> None:
        self._items = LinkedList()
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def push(self, item: Any) -> None:
        self._items.add_first(item)
        self._size += 1

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        self._size -= 1
        return self._items.remove_first()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("peek at an empty stack")
        return self._items.first()


class ListStack:
    """The same contract on a Python list: the top is the end."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def __len__(self) -> int:
        return len(self._items)

    def is_empty(self) -> bool:
        return not self._items

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        if not self._items:
            raise IndexError("peek at an empty stack")
        return self._items[-1]
