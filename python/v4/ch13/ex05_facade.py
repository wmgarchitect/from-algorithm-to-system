import random
from collections import Counter

FLOORS, BAYS = 5, 8
TYPES = ["A", "B", "C"]  # three window types of the same width


def facade(seed: int):
    """Rows from the ground up. Rules: shopfronts (S) on the ground
    floor, solid corner bays (|), and no window type next to the
    same type on its left or directly below it."""
    rng = random.Random(seed)
    rows = [["|"] + ["S"] * (BAYS - 2) + ["|"]]
    for _ in range(1, FLOORS):
        row = ["|"]
        for b in range(1, BAYS - 1):
            below = rows[-1][b]
            choices = [t for t in TYPES if t != row[-1] and t != below]
            row.append(rng.choice(choices))
        rows.append(row + ["|"])
    return rows


rows = facade(seed=7)
for row in reversed(rows):
    print(" ".join(row))
count = Counter(c for row in rows[1:] for c in row if c in TYPES)
print("window schedule:", dict(sorted(count.items())))
print("same seed, same facade:", facade(7) == rows)
print(
    "seeds 1 to 20 give",
    len({str(facade(s)) for s in range(1, 21)}),
    "different facades",
)
