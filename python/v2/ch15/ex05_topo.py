"""An order for the construction tasks: Kahn's algorithm."""

from collections import deque


def topological_order(before: list[tuple[str, str]]) -> list[str]:
    after: dict[str, list[str]] = {}
    waits: dict[str, int] = {}
    for first, then in before:
        after.setdefault(first, []).append(then)
        after.setdefault(then, [])
        waits[then] = waits.get(then, 0) + 1
        waits.setdefault(first, 0)
    ready = deque(sorted(t for t, n in waits.items() if n == 0))
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for nxt in after[task]:  # this task is done: one less to wait
            waits[nxt] -= 1
            if waits[nxt] == 0:
                ready.append(nxt)
    if len(order) < len(waits):
        stuck = sorted(t for t, n in waits.items() if n > 0)
        raise ValueError(f"cycle: {stuck} can never start")
    return order


BEFORE = [
    ("excavate", "footings"),
    ("footings", "slab"),
    ("slab", "frame"),
    ("frame", "roof"),
    ("frame", "facade"),
    ("roof", "fit-out"),
    ("facade", "fit-out"),
    ("services", "fit-out"),
]
print(" > ".join(topological_order(BEFORE)))
try:
    topological_order(BEFORE + [("fit-out", "frame")])
except ValueError as error:
    print(error)
