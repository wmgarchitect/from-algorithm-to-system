"""Size, capacity and copies after every operation."""

from dynamic_array import DynamicArray

arr = DynamicArray()
print(" op  size  cap  copies")
for n in range(1, 10):
    arr.append(n * 10)
    print(f"  + {len(arr):>4} {arr.capacity():>4} {arr.copies:>7}")
for value in (10, 20, 30, 40, 50, 60, 70):
    arr.remove(value)
    print(f"  - {len(arr):>4} {arr.capacity():>4} {arr.copies:>7}")
print(list(arr))
