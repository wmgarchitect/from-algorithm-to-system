"""Which storey holds the 10,000th square metre? Search the sums."""

from bisect import bisect_left
from itertools import accumulate

storeys = ["B1", "GF", "L1", "L2", "L3", "L4", "L5", "L6"]
areas = [2_400, 1_850, 1_850, 1_850, 1_620, 1_620, 1_400, 900]
running = list(accumulate(areas))
print(running)

for target in (1, 2_400, 2_401, 10_000, 13_490):
    i = bisect_left(running, target)
    print(f"m2 no. {target:>6,} is on {storeys[i]}")
