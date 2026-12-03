"""A singly linked list: nodes, each pointing to the next."""

from collections.abc import Iterator
from typing import Any


class Node:
    def __init__(
        self, data: Any, next_node: "Node | None" = None
    ) -> None:
        self.data = data
        self.next = next_node


class LinkedList:
    def __init__(self) -> None:
        self._head: Node | None = None

    def is_empty(self) -> bool:
        return self._head is None

    def __iter__(self) -> Iterator[Any]:
        current = self._head
        while current is not None:
            yield current.data
            current = current.next

    def first(self) -> Any:
        if self._head is None:
            raise ValueError("list is empty")
        return self._head.data

    def add_first(self, data: Any) -> None:
        self._head = Node(data, self._head)

    def add_last(self, data: Any) -> None:
        new_node = Node(data)
        if self._head is None:
            self._head = new_node
            return
        current = self._head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def _find(self, target: Any) -> Node | None:
        current = self._head
        while current is not None:
            if current.data == target:
                return current
            current = current.next
        return None

    def __contains__(self, target: Any) -> bool:
        return self._find(target) is not None

    def remove_first(self) -> Any:
        if self._head is None:
            raise ValueError("list is empty")
        data = self._head.data
        self._head = self._head.next
        return data

    def remove(self, target: Any) -> None:
        if self._head is None:
            raise ValueError(f"{target} not in list")
        if self._head.data == target:
            self._head = self._head.next
            return
        before = self._head
        while before.next is not None:
            if before.next.data == target:
                before.next = before.next.next
                return
            before = before.next
        raise ValueError(f"{target} not in list")

    def add_sorted(self, data: Any) -> None:
        if self._head is None or data <= self._head.data:
            self._head = Node(data, self._head)
            return
        before = self._head
        while before.next is not None and before.next.data < data:
            before = before.next
        before.next = Node(data, before.next)

    def reverse(self) -> None:
        previous = None
        current = self._head
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        self._head = previous
