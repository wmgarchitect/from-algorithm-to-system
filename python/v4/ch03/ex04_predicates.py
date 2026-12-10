from fractions import Fraction


def orient(p, q, r):
    """Twice the signed area of p, q, r: + left turn, - right."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def sign(v) -> str:
    return "+" if v > 0 else "-" if v < 0 else "0"


u = 2.0**-53  # the gap between floats just above 0.5
q, r = (12.0, 12.0), (24.0, 24.0)
print("floats        exact")
for j in range(11, -1, -1):
    rows = ["", ""]
    for i in range(12):
        p = (0.5 + i * u, 0.5 + j * u)
        rows[0] += sign(orient(p, q, r))
        fp, fq, fr = (tuple(map(Fraction, t)) for t in (p, q, r))
        rows[1] += sign(orient(fp, fq, fr))
    print("  ".join(rows))
