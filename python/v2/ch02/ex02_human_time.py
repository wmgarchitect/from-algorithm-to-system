"""Step counts turned into time, at ten million steps a second."""

import math

SPEED = 10_000_000  # simple steps per second (an assumption)


def human(steps: float) -> str:
    s = steps / SPEED
    if s < 1:
        return f"{s * 1000:.3g} ms"
    if s < 60:
        return f"{s:.3g} s"
    if s < 3600:
        return f"{s / 60:.3g} min"
    if s < 86_400:
        return f"{s / 3600:.3g} hours"
    if s < 86_400 * 365:
        return f"{s / 86_400:.3g} days"
    return f"{s / (86_400 * 365):,.0f} years"


for n in (1_000, 100_000, 10_000_000):
    print(f"n = {n:,}")
    print("  log n   ", human(math.log2(n)))
    print("  n       ", human(n))
    print("  n log n ", human(n * math.log2(n)))
    print("  n^2     ", human(n**2))
for n in (30, 50, 70):
    print(f"2^n, n = {n}: {human(2**n)}")
for n in (10, 15, 20):
    print(f"n!,  n = {n}: {human(math.factorial(n))}")
