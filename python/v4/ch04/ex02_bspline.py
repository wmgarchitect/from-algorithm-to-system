from curves import basis, nurbs_point

p = 3
knots = [0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 6, 6, 6]
ctrl = [(i, (-1) ** i * 0.5, 0) for i in range(9)]
w = [1] * 9

for u in (0.0, 1.5, 4.25):
    vals = [basis(i, p, u, knots) for i in range(9)]
    nz = {i: round(v, 4) for i, v in enumerate(vals) if v}
    print(f"u = {u}: non-zero {nz}, sum {sum(vals):.12f}")

# move control point 4 up by one, and see where the curve changes
moved = list(ctrl)
moved[4] = (4, 1.5, 0)
changed = [
    u / 2
    for u in range(13)
    if nurbs_point(ctrl, w, p, knots, u / 2)
    != nurbs_point(moved, w, p, knots, u / 2)
]
print("curve changed at u =", changed)
