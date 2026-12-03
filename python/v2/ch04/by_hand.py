"""By hand: predict every line this script prints, then run it."""

from bisect import bisect_left, bisect_right

from ex02_trace import find_traced

doors = [101, 103, 107, 109, 113, 127, 131]
print(find_traced(doors, 127))
print(bisect_left(doors, 108), bisect_right(doors, 109))
print(doors[bisect_left(doors, 100) :][:2])
