import math

from xform import about, apply_point, chain, fmt, rotation

# a canopy panel hinged on an inclined edge
h0, h1 = (0.0, 0.0, 3.0), (4.0, 0.0, 4.0)
panel = [h0, h1, (4.0, 2.0, 4.0), (0.0, 2.0, 3.0)]
axis = tuple(b - a for a, b in zip(h0, h1))
open30 = about(h0, rotation(axis, 30))

for p in panel:
    print(fmt(p), "->", fmt(apply_point(open30, p)))


def off_axis(p) -> float:
    """Distance from p to the hinge line."""
    d = [c - o for c, o in zip(p, h0)]
    u = [c / math.dist(h0, h1) for c in axis]
    along = sum(a * b for a, b in zip(d, u))
    return math.sqrt(sum(c * c for c in d) - along * along)


free = panel[2]
moved = apply_point(open30, free)
print(
    f"free corner off the hinge: {off_axis(free):.3f}"
    f" -> {off_axis(moved):.3f}"
)
full = chain(*[open30] * 12)  # twelve times 30 degrees
back = apply_point(full, free)
print("after 360 degrees:", fmt(back))
