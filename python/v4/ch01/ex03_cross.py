from vec import Pt, Vec, cross, length, unit

# a triangular roof facet, corners listed anticlockwise from above
a, b, c = Pt(0, 0, 3), Pt(6, 0, 3), Pt(3, 4, 5)
n = cross(b - a, c - a)
print("normal:", unit(n))
print(f"area:   {length(n) / 2:.3f} m2")

# which way does a corridor turn? sign of z of the cross product
path = [Pt(0, 0, 0), Pt(10, 0, 0), Pt(10, 8, 0), Pt(16, 8, 0)]
for p, q, r in zip(path, path[1:], path[2:]):
    turn = cross(q - p, r - q).z
    side = "left" if turn > 0 else "right" if turn < 0 else "straight"
    print(f"at {q}: {side}")


def polygon_area(pts: list[Pt]) -> float:
    """Area of a flat polygon in any plane, convex or not."""
    total = Vec(0, 0, 0)
    for p, q in zip(pts[1:], pts[2:]):
        total = total + cross(p - pts[0], q - pts[0])
    return length(total) / 2


l_room = [
    Pt(0, 0, 0),
    Pt(8, 0, 0),
    Pt(8, 3, 0),
    Pt(3, 3, 0),
    Pt(3, 7, 0),
    Pt(0, 7, 0),
]
print(f"L-shaped room: {polygon_area(l_room):.1f} m2")
