"""Five sorts on the same shuffled widths, at two sizes."""

import random
from time import perf_counter

from sorts import insertion_sort, merge_sort, quicksort, selection_sort

random.seed(1)
SIZES = (2_000, 4_000)
data = {n: [random.randint(300, 3000) for _ in range(n)] for n in SIZES}

print(f"{'algorithm':16}{'n=2,000':>10}{'n=4,000':>10}{'ratio':>7}")
for fn in (
    selection_sort,
    insertion_sort,
    merge_sort,
    quicksort,
    sorted,
):
    times = []
    for n in SIZES:
        copy = list(data[n])
        start = perf_counter()
        fn(copy)
        times.append(perf_counter() - start)
    print(
        f"{fn.__name__:16}{times[0]:10.4f}{times[1]:10.4f}"
        f"{times[1] / times[0]:7.1f}"
    )
