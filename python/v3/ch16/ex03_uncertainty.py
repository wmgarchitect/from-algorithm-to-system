"""Estimates are ranges. Ask how likely the tool is to pay."""

import random
import statistics

from payback import break_even, cumulative, monthly_hours

rng = random.Random(316)
RANGES = {  # (low, likely, high)
    "build_h": (30, 40, 90),
    "minutes": (10, 20, 25),
    "people": (3, 8, 10),
    "upkeep_h": (1, 2, 6),
}


def draw(name):
    low, likely, high = RANGES[name]
    return rng.triangular(low, high, likely)


paid, finals = 0, []
for _ in range(5000):
    saving = monthly_hours(draw("minutes"), 6, round(draw("people")))
    series = cumulative(
        draw("build_h"), saving, draw("upkeep_h"), 24, 6
    )
    month = break_even(series)
    paid += month is not None and month <= 12
    finals.append(series[-1])
print(f"pays back within a year in {paid / 50:.0f}% of 5000 trials")
q = statistics.quantiles(finals, n=10)
print(
    f"after two years: median {statistics.median(finals):.0f} h,"
    f" worst tenth below {q[0]:.0f} h, best tenth above {q[-1]:.0f} h"
)
