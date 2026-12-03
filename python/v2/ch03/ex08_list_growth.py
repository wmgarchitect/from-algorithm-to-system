"""Watch a Python list reserve memory as it grows."""

import sys

items: list[int] = []
empty = last = sys.getsizeof(items)
print(f"length 0: {empty} bytes")
for n in range(1, 60):
    items.append(n)
    now = sys.getsizeof(items)
    if now != last:
        cells = (now - empty) // 8
        print(f"length {n:>2}: {now} bytes, room for {cells}")
        last = now
