"""Elements copied while appending n items, under three policies."""


def copies_fixed(n: int, step: int) -> int:
    capacity, copies = step, 0
    for size in range(n):
        if size == capacity:
            copies += size  # move every element
            capacity += step
    return copies


def copies_double(n: int) -> int:
    capacity, copies = 1, 0
    for size in range(n):
        if size == capacity:
            copies += size
            capacity *= 2
    return copies


print(f"{'n':>7} {'+1 cell':>14} {'+50 cells':>12} {'double':>8}")
for n in (1_000, 10_000, 100_000):
    print(
        f"{n:>7,} {copies_fixed(n, 1):>14,} {copies_fixed(n, 50):>12,}"
        f" {copies_double(n):>8,}"
    )
