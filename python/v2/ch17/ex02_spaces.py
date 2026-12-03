"""Optional spaces under an area budget: greedy against the best."""

from itertools import combinations

BUDGET = 100  # m2 left in the brief
options = [  # (space, area m2, value points from the client)
    ("Gym", 60, 72),
    ("Library", 50, 55),
    ("Studio", 50, 55),
    ("Cafe", 10, 9),
]

by_density = sorted(options, key=lambda o: o[2] / o[1], reverse=True)
chosen, used = [], 0
for name, area, _ in by_density:  # best value per m2 first
    if used + area <= BUDGET:
        chosen.append(name)
        used += area
greedy_value = sum(v for n, _, v in options if n in chosen)
print("greedy:", chosen, used, "m2, value", greedy_value)

best = max(
    (
        c
        for k in range(len(options) + 1)
        for c in combinations(options, k)
        if sum(a for _, a, _ in c) <= BUDGET
    ),
    key=lambda c: sum(v for _, _, v in c),
)
print(
    "best:  ",
    [n for n, _, _ in best],
    sum(a for _, a, _ in best),
    "m2, value",
    sum(v for _, _, v in best),
)
