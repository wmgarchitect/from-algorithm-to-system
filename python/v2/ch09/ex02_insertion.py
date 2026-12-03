"""Comparisons made by two quadratic sorts on three kinds of input."""

import random

from sorts import insertion_sort, selection_sort

random.seed(4)
n = 1000
inputs = {
    "sorted": list(range(n)),
    "nearly sorted": list(range(n)),
    "shuffled": random.sample(range(n), n),
    "reversed": list(range(n, 0, -1)),
}
nearly = inputs["nearly sorted"]
for _ in range(10):  # ten random swaps of neighbours
    i = random.randrange(n - 1)
    nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]

print(f"{'input':14} {'selection':>10} {'insertion':>10}")
for name, data in inputs.items():
    s = selection_sort(list(data))
    k = insertion_sort(list(data))
    print(f"{name:14} {s:>10,} {k:>10,}")
