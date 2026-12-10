import math
import random

from spatial import KDTree

rng = random.Random(9)
pts = [(rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(20_000)]
tree = KDTree.build(pts)
print(
    f"{len(pts)} points, tree depth {tree.depth()}"
    f" (log2 n = {math.log2(len(pts)):.1f})"
)

queries = [
    (rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(200)
]
same = True
for q in queries:
    i, d = tree.nearest(q)
    brute = min(math.dist(p, q) for p in pts)
    same = same and d == brute
print("same answers as brute force:", same)
print(
    f"points examined per query: {tree.visits / len(queries):.0f}"
    f" of {len(pts)}"
)
