import random

from spatial import BVH, overlaps

rng = random.Random(10)


def element():
    """A random beam, duct or pipe as an axis-aligned box (metres)."""
    x, y, z = rng.uniform(0, 80), rng.uniform(0, 40), rng.uniform(0, 30)
    sx, sy = (
        (rng.uniform(2, 8), 0.4)
        if rng.random() < 0.5
        else (0.4, rng.uniform(2, 8))
    )
    return (x, y, z), (x + sx, y + sy, z + 0.5)


boxes = [element() for _ in range(5000)]
bvh = BVH.build(boxes)
duct = ((20.0, 10.0, 12.0), (45.0, 11.0, 12.6))  # a new duct run
hits = bvh.query(duct)
brute = [i for i, b in enumerate(boxes) if overlaps(b, duct)]
print("elements the duct's box touches:", hits)
print("same as testing all 5000:", hits == brute)
print("boxes tested by the BVH:", bvh.visits)
