"""The fewest rule packs that together run every check."""

from itertools import combinations

CHECKS = set("ABCDEFGHIJ")
PACKS = {
    "fire": set("ABCDE"),
    "access": set("FGHIJ"),
    "general": set("ABFG") | set("CH"),
    "doors": set("DI"),
    "glazing": set("EJ"),
}


def greedy_cover() -> list[str]:
    left, chosen = set(CHECKS), []
    while left:
        name = max(sorted(PACKS), key=lambda p: len(PACKS[p] & left))
        chosen.append(name)
        left -= PACKS[name]
    return chosen


def best_cover() -> list[str]:
    for k in range(1, len(PACKS) + 1):
        for combo in combinations(sorted(PACKS), k):
            if set().union(*(PACKS[p] for p in combo)) >= CHECKS:
                return list(combo)  # the first size that works
    return []


print("greedy:", greedy_cover())
print("best:  ", best_cover())
