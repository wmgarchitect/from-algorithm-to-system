"""Building a heap: n pushes against one bottom-up pass."""

import random

from heap import MinHeap

for n in (1_023, 16_383, 131_071):
    data = list(range(n, 0, -1))  # the worst order for pushes
    one_by_one = MinHeap()
    for x in data:
        one_by_one.push(x)
    bottom_up = MinHeap(data)
    print(
        f"n={n:7,}: pushes {one_by_one.swaps:9,} swaps, "
        f"bottom-up {bottom_up.swaps:7,} swaps"
    )

random.seed(3)
check = MinHeap(random.sample(range(1000), 1000))
print([check.pop() for _ in range(5)])
