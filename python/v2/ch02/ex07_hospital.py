"""Will the checks cope when the model grows 75 times?"""

import math

SPEED = 10_000_000  # simple steps per second (an assumption)
ASKED = 500  # door numbers a reviewer asks about


def report(name: str, n: int) -> None:
    checks = [
        ("missing property  O(n)", n),
        ("duplicates, pairs O(n^2)", n * (n - 1) / 2),
        ("lookups, scan     O(m n)", ASKED * n),
        (
            "lookups, sorted   O((n+m) log n)",
            (n + ASKED) * math.log2(n),
        ),
    ]
    print(f"{name}, n = {n:,}")
    for label, steps in checks:
        print(f"  {label:<33} {steps / SPEED:>10.3f} s")


report("villa", 2_000)
report("hospital", 150_000)
