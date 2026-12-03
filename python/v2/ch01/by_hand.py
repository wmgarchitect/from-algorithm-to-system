"""By hand: predict every line this script prints, then run it."""

levels = ["L02", "L00", "L01", "L00", "B01"]
seen = set(levels)
print(len(levels), len(seen))
print(sorted(seen))
print("L03" in seen, levels.index("L00"))

stack = list(levels)
queue = list(levels)
print(stack.pop(), queue.pop(0))

count: dict[str, int] = {}
for level in levels:
    count[level] = count.get(level, 0) + 1
print(count)
