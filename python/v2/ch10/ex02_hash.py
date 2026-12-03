"""From a text key to a bucket: a good hash and a bad one."""

import random
from collections import Counter

from hash_table import text_hash


def sum_hash(key: str) -> int:
    return sum(ord(ch) for ch in key)  # ignores the order of letters


for key in ["A-12", "A-21", "W-101", "W-110"]:
    print(f"{key:6} sum {sum_hash(key):4}   poly {text_hash(key):>10}")

random.seed(2)
tags = [f"D-{random.randint(0, 9999):04d}" for _ in range(1000)]
for name, fn in [("sum", sum_hash), ("poly", text_hash)]:
    loads = Counter(fn(t) % 1024 for t in tags)  # 1,024 buckets
    print(
        f"{name:5} buckets used {len(loads):4}, longest chain "
        f"{max(loads.values()):3}"
    )
