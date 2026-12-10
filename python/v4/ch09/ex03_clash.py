import random

from spatial import BVH, overlaps

rng = random.Random(11)


def boxes(n, size):
    out = []
    for _ in range(n):
        x, y, z = (rng.uniform(0, 60) for _ in range(3))
        out.append(((x, y, z), (x + size, y + size / 4, z + size / 8)))
    return out


structure = boxes(3000, 6.0)
services = boxes(2000, 4.0)
bvh = BVH.build(structure)
pairs = [(i, j) for j, s in enumerate(services) for i in bvh.query(s)]
tests = bvh.visits
print(
    f"{len(pairs)} clash candidates from {len(structure)} x"
    f" {len(services)} = {len(structure) * len(services):,} pairs"
)
print(f"box tests in the tree: {tests:,}")
sample = rng.sample(range(len(services)), 100)
check = all(
    sorted(
        i for i, b in enumerate(structure) if overlaps(b, services[j])
    )
    == bvh.query(services[j])
    for j in sample
)
print("100 services checked against brute force:", check)
