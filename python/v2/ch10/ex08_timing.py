"""Finding 20,000 hosts: scanning a list against asking a dict."""

import random
from time import perf_counter

random.seed(8)
walls = [f"{random.getrandbits(40):010x}" for _ in range(20_000)]
hosts = random.choices(walls, k=20_000)

start = perf_counter()
found = sum(1 for h in hosts if h in walls)  # a scan per question
print(f"list: {found:,} found in {perf_counter() - start:6.2f} s")

start = perf_counter()
wall_set = set(walls)
found = sum(1 for h in hosts if h in wall_set)  # one lookup each
print(f"set:  {found:,} found in {perf_counter() - start:6.3f} s")
