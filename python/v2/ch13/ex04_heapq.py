"""heapq: Python's heap functions on a plain list."""

import heapq
from itertools import count

issues: list[tuple[int, int, str]] = []
order = count()  # breaks ties: equal severities leave in arrival order
for severity, text in [
    (2, "door without fire rating"),
    (1, "wall without type"),
    (2, "space without number"),
    (3, "duplicate GUID"),
]:
    heapq.heappush(issues, (-severity, next(order), text))  # max first

while issues:
    neg, _, text = heapq.heappop(issues)
    print(-neg, text)

gaps = {
    "Living": 2.5,
    "Kitchen": -1.0,
    "Bed 1": 0.4,
    "Bed 2": -1.2,
    "Bath": 0.4,
    "Hall": -0.2,
}
worst = heapq.nlargest(3, gaps, key=lambda room: abs(gaps[room]))
print("three worst:", worst)

by_storey = [
    [("08:10", "L1"), ("09:40", "L1")],
    [("08:05", "L2"), ("08:50", "L2")],
    [("09:00", "L3")],
]
print([t for t, _ in heapq.merge(*by_storey)])
