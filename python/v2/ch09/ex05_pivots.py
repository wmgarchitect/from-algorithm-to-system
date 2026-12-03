"""How deep does quicksort go? It depends on the pivot rule."""

import random


def sort_depth(values: list[int], rule: str) -> int:
    """Levels of calls quicksort makes with a two-way partition."""
    if len(values) < 2:
        return 0
    if rule == "first":
        i = 0
    elif rule == "middle":
        i = len(values) // 2
    else:
        i = random.randrange(len(values))
    pivot = values[i]
    rest = values[:i] + values[i + 1 :]
    lower = [v for v in rest if v < pivot]
    higher = [v for v in rest if v >= pivot]
    return 1 + max(sort_depth(lower, rule), sort_depth(higher, rule))


random.seed(7)
ordered = list(range(512))
shuffled = random.sample(ordered, len(ordered))
same = [1200] * 512

print(f"{'pivot':8} {'sorted':>7} {'shuffled':>9} {'all equal':>10}")
for rule in ["first", "middle", "random"]:
    depths = [
        sort_depth(data, rule) for data in (ordered, shuffled, same)
    ]
    print(f"{rule:8} {depths[0]:>7} {depths[1]:>9} {depths[2]:>10}")
