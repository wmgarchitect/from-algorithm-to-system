import math
import random

from spatial import KDTree

R, ARC, H = 12.0, 15.0, 4.0  # a curved wall: radius, length, height
STEP = 0.05  # design points every 50 mm


def on_wall(s, z, off=0.0):
    """The point at arc length s and height z, off metres outward."""
    t = s / R
    return ((R + off) * math.cos(t), (R + off) * math.sin(t), z)


design = [
    on_wall(i * STEP, j * STEP)
    for i in range(int(ARC / STEP) + 1)
    for j in range(int(H / STEP) + 1)
]
tree = KDTree.build(design)

# the as-built scan: 3 mm noise, and a bulge of up to 30 mm
rng = random.Random(12)
scan = []
for _ in range(20_000):
    s, z = rng.uniform(0, ARC), rng.uniform(0, H)
    bulge = 0.030 * max(0.0, 1 - math.hypot(s - 9, z - 2.5) / 1.2)
    scan.append(on_wall(s, z, bulge + rng.gauss(0, 0.003)))

flags, worst = [], 0.0
for p in scan:
    i, d = tree.nearest(p)
    q = design[i]
    n = (q[0] / R, q[1] / R, 0.0)  # the wall's outward normal at q
    dev = sum((a - b) * c for a, b, c in zip(p, q, n))
    worst = max(worst, abs(dev))
    if abs(dev) > 0.020:
        flags.append(p)
print(f"{len(design):,} design points, {len(scan):,} scan points")
print(f"points examined per query: {tree.visits / len(scan):.0f}")
print(
    f"largest deviation {worst * 1000:.0f} mm;"
    f" {len(flags)} points beyond 20 mm"
)
xs = [math.atan2(p[1], p[0]) * R for p in flags]
zs = [p[2] for p in flags]
print(
    f"flagged zone: arc {min(xs):.1f} to {max(xs):.1f} m,"
    f" height {min(zs):.1f} to {max(zs):.1f} m"
)
