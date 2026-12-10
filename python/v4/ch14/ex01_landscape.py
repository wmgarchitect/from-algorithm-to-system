import math
import random

from opt import hill_climb


def glare_penalty(x):
    """A made-up objective with a valley about every 2 units; the
    deepest is near x = 5.8."""
    v = x[0]
    return 0.05 * (v - 6) ** 2 + math.sin(3 * v) + 1.2


rng = random.Random(14)
for start in (0.5, 2.5, 4.5, 6.5, 8.5):
    x, fx = hill_climb(glare_penalty, [start], 0.1, rng, 500, 0, 10)
    print(f"start {start}: stuck at x = {x[0]:.2f}, value {fx:.3f}")
grid = min((glare_penalty([k / 1000]), k / 1000) for k in range(10001))
print(f"fine grid search: x = {grid[1]:.2f}, value {grid[0]:.3f}")
