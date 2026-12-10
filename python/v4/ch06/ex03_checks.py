from mesh import check, euler

cube = [
    (0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
    (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7),
]  # fmt: skip

flipped = list(cube)
flipped[1] = (7, 6, 5, 4)  # the top, listed clockwise
print("one face flipped:", check(flipped)["flipped"])

fin = cube + [(0, 1, 8, 9)]  # a fin hanging off the bottom edge
report = check(fin)
print(
    "a fin on edge 0-1:",
    report["non-manifold"],
    "| naked:",
    len(report["naked"]),
)
print("V - E + F with the fin:", euler(fin))
