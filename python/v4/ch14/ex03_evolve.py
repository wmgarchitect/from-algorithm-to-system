import random

from louvres import daylight, heat
from opt import evolve


def score(angles):
    """One number to minimise: heat counts, daylight is a credit."""
    return 0.5 * heat(angles) - 0.5 * daylight(angles)


best, value, history = evolve(score, 6, 0, 80, random.Random(14))
for g in range(0, 60, 10):
    print(f"generation {g:2}: best score {history[g]:+.4f}")
print("angles:", [round(a) for a in best])
print(f"daylight {daylight(best):.3f}, heat {heat(best):.3f}")
