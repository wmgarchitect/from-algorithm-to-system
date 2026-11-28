"""A tuple is fixed, but what it points to may not be."""

opening = ("D-101", [900, 2100])      # tag, [width, height]
copy_of_value = ("D-101", [900, 2100])
print(opening == copy_of_value)

opening[1][0] = 1000                  # widen the door
print(opening)
print(opening == copy_of_value)

try:
    index = {opening: "Level 1"}
except TypeError as err:
    print("cannot be a dict key:", err)

fixed = ("D-101", (900, 2100))
index = {fixed: "Level 1"}
print(index[("D-101", (900, 2100))])
