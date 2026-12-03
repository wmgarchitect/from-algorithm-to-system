"""Constants fade as n grows; the largest term decides."""

print(f"{'n':>6} {'4n+12':>7} {'/ n':>7} {'pairs':>11} {'/ n^2':>8}")
for n in (10, 100, 1_000, 10_000):
    f = 4 * n + 12
    pairs = n * (n - 1) // 2
    print(
        f"{n:>6} {f:>7} {f / n:>7.4f} {pairs:>11,} {pairs / n**2:>8.5f}"
    )
