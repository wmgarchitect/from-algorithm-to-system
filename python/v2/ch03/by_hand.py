"""By hand: predict every line this script prints, then run it."""

from dynamic_array import DynamicArray

arr = DynamicArray(3)
for room in ["R1", "R2", "R3", "R4"]:
    arr.append(room)
print(len(arr), arr.capacity(), arr.copies)

arr.remove("R2")
print(list(arr), arr[1])

arr.remove("R1")
arr.remove("R4")
print(len(arr), arr.capacity(), arr.copies)

grid = [[0] * 3 for _ in range(2)]
grid[1][2] = 7
print(grid)
