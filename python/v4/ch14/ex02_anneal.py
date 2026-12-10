import math
import random

from opt import anneal, hill_climb


def rugged(x):
    """Rastrigin's function: a bowl covered in local valleys.
    Its minimum is 0, at the origin."""
    return 10 * len(x) + sum(
        v * v - 10 * math.cos(2 * math.pi * v) for v in x
    )


climb, cool = [], []
for seed in range(10):
    start = [random.Random(seed).uniform(-5, 5) for _ in range(2)]
    climb.append(hill_climb(rugged, start, 0.3, random.Random(seed),
                            4000, -5, 5)[1])  # fmt: skip
    cool.append(anneal(rugged, start, 0.3, random.Random(seed),
                       4000, -5, 5, t0=10.0)[1])  # fmt: skip
print("hill climbing, best of each run:", [round(v, 2) for v in climb])
print("annealing,     best of each run:", [round(v, 2) for v in cool])
print(
    f"runs reaching below 0.1: climbing {sum(v < 0.1 for v in climb)},"
    f" annealing {sum(v < 0.1 for v in cool)}"
)
