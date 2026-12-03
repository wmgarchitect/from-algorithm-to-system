"""Python's bisect module: search and insert in sorted lists."""

from bisect import bisect_left, bisect_right, insort

levels = [-3.20, 0.00, 3.60, 7.20, 10.80, 14.40]  # storey levels, m
insort(levels, 5.40)  # a mezzanine
print(levels)

# which storey contains a point at height z?
for z in (-1.0, 0.0, 6.1, 20.0):
    i = bisect_right(levels, z) - 1
    print(
        f"z = {z:>5}: storey from {levels[i]:.2f}"
        if i >= 0
        else f"z = {z:>5}: below the lowest level"
    )

# every level between 3 m and 11 m
lo, hi = bisect_left(levels, 3.0), bisect_right(levels, 11.0)
print(levels[lo:hi])
