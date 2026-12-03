"""Emptying 100,000 items from the front: list against deque."""

from collections import deque
from time import perf_counter

N = 100_000
items = list(range(N))
start = perf_counter()
while items:
    items.pop(0)
print(f"list.pop(0)      {perf_counter() - start:6.3f} s")

queue = deque(range(N))
start = perf_counter()
while queue:
    queue.popleft()
print(f"deque.popleft()  {perf_counter() - start:6.3f} s")
