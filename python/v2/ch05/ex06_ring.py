"""The corners of a tower floor as a circular list."""

from linked_list import Node


def make_ring(values: list[str]) -> Node:
    head = Node(values[0])
    current = head
    for value in values[1:]:
        current.next = Node(value)
        current = current.next
    current.next = head  # close the loop
    return head


def walk(start: Node, steps: int) -> list[str]:
    visited = []
    current: Node | None = start
    for _ in range(steps):
        assert current is not None
        visited.append(current.data)
        current = current.next
    return visited


corner = make_ring(["N", "E", "S", "W"])
print(walk(corner, 6))
