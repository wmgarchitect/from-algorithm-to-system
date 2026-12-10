from xform import (
    chain,
    identity,
    mirror,
    rotation,
    scaling,
    translation,
)


def close(a, b, tol=1e-12) -> bool:
    return all(
        abs(a[i][j] - b[i][j]) <= tol
        for i in range(4)
        for j in range(4)
    )


def transpose3(m):
    """Transpose of the 3 x 3 part, with no translation."""
    rows = [[m[j][i] for j in range(3)] + [0.0] for i in range(3)]
    return tuple(map(tuple, rows)) + ((0.0, 0.0, 0.0, 1.0),)


def det3(m) -> float:
    (a, b, c), (d, e, f), (g, h, i) = (r[:3] for r in m[:3])
    return (
        a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    )


axis = (1, 1, 0)
move, unmove = translation(4, -2, 1), translation(-4, 2, -1)
turn, unturn = rotation(axis, 40), rotation(axis, -40)
print("move, then unmove: ", close(chain(move, unmove), identity()))
print("turn, then unturn: ", close(chain(turn, unturn), identity()))
print("unturn = transpose:", close(unturn, transpose3(turn)))

both = chain(turn, move)
print(
    "undo, reverse order:",
    close(chain(both, unmove, unturn), identity()),
)
print(
    "undo, same order:   ",
    close(chain(both, unturn, unmove), identity()),
)

for name, m in (
    ("rotation", turn),
    ("scale 2, 2, 1", scaling(2, 2, 1)),
    ("mirror in x", mirror((1, 0, 0))),
    ("flatten to plan", scaling(1, 1, 0)),
):
    print(f"det {name:16} {round(det3(m), 3) + 0.0:+.3f}")
