from poly import signed_area


def line_meet(p, d, q, e):
    """Where the lines p + s d and q + t e meet."""
    den = d[0] * e[1] - d[1] * e[0]
    s = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return (p[0] + s * d[0], p[1] + s * d[1])


def offset(pts, dist):
    """Move every edge of an anticlockwise polygon inwards by dist,
    and join neighbours where their moved lines meet (mitre)."""
    moved = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = (dx * dx + dy * dy) ** 0.5
        nx, ny = -dy / n * dist, dx / n * dist  # left of the edge
        moved.append(((a[0] + nx, a[1] + ny), (dx, dy)))
    return [
        line_meet(*moved[i - 1], *moved[i]) for i in range(len(moved))
    ]


plot = [(0, 0), (30, 0), (30, 20), (0, 20)]
for name, poly in (
    ("rectangle", plot),
    ("sharp corner", [(0, 0), (30, 0), (2, 6)]),
):
    inner = offset(poly, 3.0)
    pts = ", ".join(f"({x:.1f}, {y:.1f})" for x, y in inner)
    print(f"{name}: {pts}")
    print(f"  area {signed_area(poly):.1f} -> {signed_area(inner):.1f}")
print("rectangle offset by 11:", signed_area(offset(plot, 11.0)))
