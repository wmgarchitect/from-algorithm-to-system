"""A call tree with repeated work, and what a cache does to it."""

from functools import cache

calls = 0


def ways(n: int) -> int:
    """Ways to climb n steps taking one or two steps at a time."""
    global calls
    calls += 1
    if n <= 1:
        return 1
    return ways(n - 1) + ways(n - 2)


@cache
def ways_cached(n: int) -> int:
    if n <= 1:
        return 1
    return ways_cached(n - 1) + ways_cached(n - 2)


for n in (5, 10, 20, 30):
    calls = 0
    print(f"n={n:2}  ways={ways(n):>9,}  calls={calls:>9,}")
print(ways_cached(30), ways_cached.cache_info().misses)
