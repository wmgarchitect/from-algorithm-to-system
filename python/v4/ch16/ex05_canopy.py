import math

from panels import grid, tri_area, warp

FLAT, COLD = 0.002, 0.015  # limits agreed with the facade engineer


def roof(u, v):
    """A 30 x 18 m barrel vault with a raised bump over the entrance."""
    bump = 2.0 * math.exp(-((u - 0.7) ** 2 + (v - 0.5) ** 2) / 0.02)
    return (30 * u, 18 * v, 5 + 2 * math.sin(math.pi * v) + bump)


panels = grid(roof, 20, 12)
count = {"flat": 0, "cold bent": 0, "split": 0}
glass = 0.0
for a, b, c, d in panels:
    w = warp(a, b, c, d)
    kind = (
        "flat" if w <= FLAT else "cold bent" if w <= COLD else "split"
    )
    count[kind] += 1
    glass += tri_area(a, b, c) + tri_area(a, c, d)
print(f"{len(panels)} panels of 1.5 m, {glass:.1f} m2 of glass")
for kind, n in count.items():
    print(f"  {kind:10} {n:4}  {100 * n / len(panels):5.1f} %")
pieces = count["flat"] + count["cold bent"] + 2 * count["split"]
print(f"pieces of glass to make: {pieces}")
