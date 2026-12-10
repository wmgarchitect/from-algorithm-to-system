from fractions import Fraction

# a small triangle of a terrain mesh, in survey coordinates (m)
tri = [
    (412_067.182, 4_520_423.717),
    (412_067.913, 4_520_423.934),
    (412_067.294, 4_520_424.611),
]


def shoelace(pts):
    s = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += x1 * y2 - x2 * y1
    return s / 2


x0, y0 = tri[0]
local = [(x - x0, y - y0) for x, y in tri]
exact = shoelace([(Fraction(x), Fraction(y)) for x, y in tri])
print(f"raw coordinates:   {shoelace(tri):.6f}")
print(f"from first point:  {shoelace(local):.6f}")
print(f"exact (fractions): {float(exact):.6f}")
