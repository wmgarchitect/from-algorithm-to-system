import random

import numpy as np

from spatial import KDTree

rng = random.Random(9)
pts = [(rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(20_000)]
queries = [
    (rng.uniform(0, 100), rng.uniform(0, 60)) for _ in range(2_000)
]

P, Q = np.array(pts), np.array(queries)
nearest = np.empty(len(Q), dtype=int)
for start in range(0, len(Q), 250):  # 250 x 20,000 distances at a time
    block = Q[start : start + 250]
    d2 = ((block[:, None, :] - P[None, :, :]) ** 2).sum(axis=2)
    nearest[start : start + 250] = d2.argmin(axis=1)

tree = KDTree.build(pts)
agree = all(
    tree.nearest(q)[0] == int(i) for q, i in zip(queries, nearest)
)
print("numpy brute force and the k-d tree agree:", agree)
print(f"distances numpy computed: {len(Q) * len(P):,}")
print(f"points the tree examined: {tree.visits:,}")
