"""Adding and removing at the front: list, linked list, deque."""

from collections import deque
from collections.abc import Callable
from time import perf_counter

from linked_list import LinkedList

N = 100_000


def timed(
    label: str, add: Callable[[int], None], remove: Callable[[], object]
) -> None:
    start = perf_counter()
    for i in range(N):
        add(i)
    for _ in range(N):
        remove()
    print(f"{label:24} {perf_counter() - start:6.2f} s")


items: list[int] = []
timed(
    "list insert(0)/pop(0)",
    lambda x: items.insert(0, x),
    lambda: items.pop(0),
)
chain = LinkedList()
timed("LinkedList first", chain.add_first, chain.remove_first)
ends: deque[int] = deque()
timed("deque left", ends.appendleft, ends.popleft)
