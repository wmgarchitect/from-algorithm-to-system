"""A heap in an array: parents and children by arithmetic."""

from heap import MinHeap

severities = [7, 3, 9, 1, 5, 8, 2]
heap = MinHeap()
for s in severities:
    heap.push(s)
a = heap.as_list()
print("array:", a)

level, start = 0, 0
while start < len(a):  # print the tree level by level
    width = 2**level
    print(f"level {level}:", a[start : start + width])
    start, level = start + width, level + 1

i = 1
print(
    f"a[{i}] = {a[i]}: parent a[{(i - 1) // 2}], children "
    f"a[{2 * i + 1}] and a[{2 * i + 2}]"
)
