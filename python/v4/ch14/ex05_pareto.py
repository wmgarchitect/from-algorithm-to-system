import random

from louvres import daylight, heat
from opt import nondominated

rng = random.Random(14)
designs = [[rng.uniform(0, 80) for _ in range(6)] for _ in range(3000)]
objs = [(heat(d), -daylight(d)) for d in designs]  # both minimised
front = sorted(nondominated(objs), key=lambda i: objs[i][0])
print(f"{len(front)} of {len(designs)} designs are on the Pareto front")

h0, d0 = objs[front[0]]
h1, d1 = objs[front[-1]]


def knee_distance(i):
    """Distance from the straight line joining the two extremes,
    in normalised objectives: large means a good compromise."""
    h, d = (objs[i][0] - h0) / (h1 - h0), (objs[i][1] - d0) / (d1 - d0)
    return abs(h - d) / 2**0.5


knee = max(front, key=knee_distance)
for name, i in (("least heat", front[0]), ("knee", knee),
                ("most daylight", front[-1])):  # fmt: skip
    h, d = objs[i]
    angles = [round(a) for a in designs[i]]
    print(f"{name:13} heat {h:.3f} daylight {-d:.3f} angles {angles}")
