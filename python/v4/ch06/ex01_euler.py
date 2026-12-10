from mesh import check, euler

# a unit cube: 8 vertices, 6 quads, anticlockwise from outside
cube = [
    (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
    (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7),
]  # fmt: skip
print("cube:      V - E + F =", euler(cube))
print("           naked edges:", len(check(cube)["naked"]))

open_box = cube[1:]  # take the bottom off
print("open box:  V - E + F =", euler(open_box))
print("           naked edges:", check(open_box)["naked"])

# the cube's top split into two triangles: still a sphere
split = cube[:1] + [(4, 5, 6), (4, 6, 7)] + cube[2:]
print("split top: V - E + F =", euler(split))
