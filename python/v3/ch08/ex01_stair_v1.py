"""A stair report written straight down, all details at once."""

LEVELS = [("L00", 0.0), ("L01", 3.15), ("L02", 6.3), ("L03", 9.6)]
WELL = 4.5  # length available for the flight, m


def stair_report(levels, lower, upper):
    i = 0
    while levels[i][0] != lower:
        i = i + 1
    j = 0
    while levels[j][0] != upper:
        j = j + 1
    rise = levels[j][1] - levels[i][1]
    n = 1
    while rise / n > 0.18:
        n = n + 1
    r = rise / n
    g = 0.63 - 2 * r
    if (n - 1) * g > WELL:
        g = WELL / (n - 1)
    ok = 0.60 <= 2 * r + g <= 0.65 and g >= 0.25
    line = f"{lower}-{upper}: {n} x {r * 1000:.0f} mm risers, "
    line += f"going {g * 1000:.0f} mm"
    if not ok:
        line += ", NOT COMFORTABLE"
    print(line)


for k in range(len(LEVELS) - 1):
    stair_report(LEVELS, LEVELS[k][0], LEVELS[k + 1][0])
