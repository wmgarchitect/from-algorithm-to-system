"""The flat of chapter 2.14 as a dict of sorted neighbour lists."""

DOORS = [
    ("Entry", "Hall"),
    ("Hall", "Living"),
    ("Hall", "Kitchen"),
    ("Hall", "Bath"),
    ("Hall", "Bed 1"),
    ("Living", "Kitchen"),
    ("Living", "Balcony"),
    ("Bed 1", "Bed 2"),
]

FLAT: dict[str, list[str]] = {}
for a, b in DOORS:
    FLAT.setdefault(a, []).append(b)
    FLAT.setdefault(b, []).append(a)
for room in FLAT:
    FLAT[room].sort()
