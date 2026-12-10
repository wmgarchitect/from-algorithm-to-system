# yearly solar radiation on a 24 x 9 m facade, kWh/m2, from an
# analysis grid every 6 m along and 4.5 m up (a coarse simulation)
GRID = [
    [620, 700, 780, 760, 690],  # y = 0
    [680, 790, 900, 880, 760],  # y = 4.5
    [700, 840, 980, 950, 800],  # y = 9
]
DX, DY = 6.0, 4.5


def radiation(x, y):
    """Bilinear interpolation between the four nearest grid values."""
    i = min(int(x / DX), len(GRID[0]) - 2)
    j = min(int(y / DY), len(GRID) - 2)
    s, t = x / DX - i, y / DY - j
    a, b = GRID[j][i], GRID[j][i + 1]
    c, d = GRID[j + 1][i], GRID[j + 1][i + 1]
    return (
        (1 - s) * (1 - t) * a
        + s * (1 - t) * b
        + (1 - s) * t * c
        + s * t * d
    )


LOW, HIGH = 650, 950  # radiation range mapped to openness
total = 0.0
for row in range(5, -1, -1):
    y = 0.75 + 1.5 * row
    line = ""
    for col in range(12):
        x = 1.0 + 2.0 * col
        r = radiation(x, y)
        s = min(1.0, max(0.0, (r - LOW) / (HIGH - LOW)))
        openness = 0.7 - 0.5 * s  # 70 % open where cool, 20 % hottest
        total += openness
        line += f"{round(openness * 10):2d}"
    print(line)
print(f"average openness {total / 72:.0%}")
