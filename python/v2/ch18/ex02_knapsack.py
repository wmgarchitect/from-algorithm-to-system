"""Optional spaces under an area budget, solved exactly with a grid."""

BUDGET = 10  # in units of 10 m2
options = [
    ("Gym", 6, 72),
    ("Library", 5, 55),
    ("Studio", 5, 55),
    ("Cafe", 1, 9),
]

# best[i][b]: the best value using the first i options within b units
best = [[0] * (BUDGET + 1) for _ in range(len(options) + 1)]
for i, (_, area, value) in enumerate(options, start=1):
    for b in range(BUDGET + 1):
        best[i][b] = best[i - 1][b]  # leave option i out
        if area <= b:  # or take it, if it fits
            best[i][b] = max(best[i][b], best[i - 1][b - area] + value)

print("units:   " + " ".join(f"{b:3}" for b in range(BUDGET + 1)))
for i, row in enumerate(best):
    name = options[i - 1][0] if i else "-"
    print(f"{name:8} " + " ".join(f"{v:3}" for v in row))

chosen, b = [], BUDGET  # walk back up the grid to see what was taken
for i in range(len(options), 0, -1):
    if best[i][b] != best[i - 1][b]:
        chosen.append(options[i - 1][0])
        b -= options[i - 1][1]
print("take:", chosen[::-1], "value", best[-1][BUDGET])
