from nurbs_surface import surface
from surfaces import curvatures, principal

# a freeform roof, 30 x 20 m: heights of a 5 x 4 control grid
heights = [
    [4.0, 5.0, 5.0, 4.0],
    [5.0, 8.0, 8.0, 5.0],
    [5.0, 7.0, 7.0, 5.0],
    [5.0, 5.0, 5.0, 5.0],
    [4.0, 9.0, 9.0, 4.0],
]
grid = [
    [(7.5 * i, 20 / 3 * j, heights[i][j]) for j in range(4)]
    for i in range(5)
]
roof = surface(grid)

FLAT = 1 / 50  # radii over 50 m count as flat for these sheets


def kind(u, v) -> str:
    k1, k2 = principal(*curvatures(roof, u, v))
    big, small = max(abs(k1), abs(k2)), min(abs(k1), abs(k2))
    if big <= FLAT:
        return "."  # flat sheet
    if small <= FLAT:
        return "|"  # bends one way: cold-rolled sheet
    return "+" if k1 * k2 > 0 else "x"  # dome or saddle


rows = []
for j in range(9, -1, -1):
    v = (j + 0.5) / 10
    rows.append("".join(kind((i + 0.5) / 15, v) for i in range(15)))
print("\n".join(rows))
cells = "".join(rows)
for mark, name in (
    (".", "flat"),
    ("|", "single curved"),
    ("+", "dome"),
    ("x", "saddle"),
):
    print(f"{name:14} {cells.count(mark):3} of {len(cells)} panels")
