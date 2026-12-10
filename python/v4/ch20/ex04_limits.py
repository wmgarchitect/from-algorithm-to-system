import math

RATE = 10_000_000  # distance checks per second, an assumption


def job(width, depth, cell, columns):
    cells = math.ceil(width / cell) * math.ceil(depth / cell)
    return cells, cells * columns


requests = [
    ("one bay", 6, 6, 0.5, 4),
    ("a floor", 60, 40, 0.25, 120),
    ("at the cell limit", 125, 125, 0.25, 500),
    ("a typo: cell 0.001", 60, 40, 0.001, 120),
    ("a site in mm", 60000, 40000, 0.25, 120),
]
for name, w, d, cell, cols in requests:
    cells, checks = job(w, d, cell, cols)
    seconds = checks / RATE
    when = (
        f"{seconds:10.3f} s"
        if seconds < 3600
        else f"{seconds / 86400:10.1f} days"
    )
    print(f"{name:20} {cells:>15,} cells {when}")
