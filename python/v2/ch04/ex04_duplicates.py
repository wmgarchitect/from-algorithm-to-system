"""With duplicates, binary search lands on any copy; bisect does not."""

from bisect import bisect_left, bisect_right

from sorted_array import SortedArray

codes = SortedArray(8)
for code in (5, 3, 5, 8, 5, 1, 9):
    codes.add(code)
values = list(codes)
print(values)
print("find(5):", codes.find(5))
print(
    "first 5:",
    bisect_left(values, 5),
    " after last 5:",
    bisect_right(values, 5),
)
print("how many 5s:", bisect_right(values, 5) - bisect_left(values, 5))
print("where 4 would go:", bisect_left(values, 4))
