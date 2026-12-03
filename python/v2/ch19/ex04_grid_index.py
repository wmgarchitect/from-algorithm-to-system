"""The nearest column to a point: every column, or a grid of buckets."""

import math
import random

random.seed(19)
columns = [
    (random.uniform(0, 120), random.uniform(0, 60)) for _ in range(4000)
]  # a large site, in metres
CELL = 6.0  # bucket size in metres

grid: dict[tuple[int, int], list[tuple[float, float]]] = {}
for c in columns:  # O(n) once: each column into its bucket
    grid.setdefault((int(c[0] // CELL), int(c[1] // CELL)), []).append(
        c
    )


def nearest_brute(
    p: tuple[float, float],
) -> tuple[tuple[float, float], int]:
    return min(columns, key=lambda c: math.dist(c, p)), len(columns)


def nearest_grid(
    p: tuple[float, float],
) -> tuple[tuple[float, float], int]:
    cx, cy = int(p[0] // CELL), int(p[1] // CELL)
    best, best_d, checked, ring = None, math.inf, 0, 0
    while True:
        for dx in range(-ring, ring + 1):
            for dy in range(-ring, ring + 1):
                if max(abs(dx), abs(dy)) != ring:
                    continue  # inner buckets were searched already
                for c in grid.get((cx + dx, cy + dy), []):
                    checked += 1
                    if math.dist(c, p) < best_d:
                        best, best_d = c, math.dist(c, p)
        # any column outside rings 0..ring is at least ring * CELL away
        if best_d <= ring * CELL:
            break
        ring += 1
    assert best is not None
    return best, checked


if __name__ == "__main__":
    for p in [(10.0, 10.0), (60.0, 30.0), (119.0, 1.0)]:
        (b, nb), (g, ng) = nearest_brute(p), nearest_grid(p)
        print(f"{p}: same {b == g}, distances computed {nb} vs {ng}")
