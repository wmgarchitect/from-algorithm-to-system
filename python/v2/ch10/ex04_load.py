"""Load factor: keys per bucket, and what a lookup costs."""

import random

from hash_table import HashTable

random.seed(5)
keys = [f"{random.getrandbits(64):016x}" for _ in range(4000)]

print(f"{'buckets':>8} {'load':>6} {'longest':>8} {'avg look':>9}")
for buckets in (8000, 4000, 1000, 250):
    table = HashTable(buckets)
    table.MAX_LOAD = float("inf")  # no resizing for this experiment
    for k in keys:
        table.put(k, None)
    lengths = table.chain_lengths()
    # a successful lookup reads, on average, half its chain plus one
    looks = sum(n * (n + 1) / 2 for n in lengths) / len(keys)
    print(
        f"{buckets:>8} {len(keys) / buckets:6.2f} {max(lengths):>8}"
        f" {looks:9.2f}"
    )
