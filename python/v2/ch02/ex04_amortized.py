"""The cost of m appends to a list that doubles when it is full."""


def doubling_cost(m: int) -> tuple[int, int]:
    capacity, size, total, worst = 1, 0, 0, 0
    for _ in range(m):
        cost = 1  # place the new element
        if size == capacity:
            cost += size  # move every element to a larger block
            capacity *= 2
        size += 1
        total += cost
        worst = max(worst, cost)
    return total, worst


for m in (1_000, 1_000_000):
    total, worst = doubling_cost(m)
    print(
        f"m = {m:>9,}: total {total:>9,}, worst {worst:>7,},"
        f" average {total / m:.3f}"
    )
