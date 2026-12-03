"""By hand: predict every line this script prints, then run it."""

import heapq

from heap import MinHeap

h = MinHeap([5, 2, 8, 1])
print(h.as_list(), h.peek())
h.push(0)
print(h.as_list())
print(h.pop(), h.pop(), len(h))

q: list[tuple[int, str]] = []
for sev, name in [(2, "B"), (1, "A"), (2, "C")]:
    heapq.heappush(q, (-sev, name))
print([heapq.heappop(q)[1] for _ in range(3)])
