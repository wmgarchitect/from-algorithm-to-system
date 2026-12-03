"""Reversing a list in place, one reference at a time."""

from linked_list import Node


def show(head: Node | None) -> str:
    parts = []
    while head is not None:
        parts.append(head.data)
        head = head.next
    return " -> ".join(parts) if parts else "(empty)"


def reverse_traced(head: Node | None) -> Node | None:
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
        print(f"done: {show(previous):22} rest: {show(current)}")
    return previous


head = Node("A", Node("B", Node("C", Node("D"))))
head = reverse_traced(head)
print(show(head))
