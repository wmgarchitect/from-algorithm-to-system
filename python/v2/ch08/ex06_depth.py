"""The depth limit: recursion stops near 1,000 nested calls."""

import sys

from ex01_count import count_loop, count_rec

print(sys.getrecursionlimit())

deep: list = ["Bolt-01"]
for _ in range(5000):
    deep = [deep]

print(count_loop(deep))
try:
    print(count_rec(deep))
except RecursionError:
    print("RecursionError: too many nested calls")
