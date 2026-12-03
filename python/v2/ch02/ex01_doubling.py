"""Double the input and watch how the work grows."""


def sum_steps(areas: list[int]) -> int:
    steps = 0
    for _ in areas:
        steps += 1
    return steps


def pair_steps(points: list[int]) -> int:
    steps = 0
    for i in range(len(points)):
        for _ in range(i + 1, len(points)):
            steps += 1
    return steps


def halving_steps(values: list[int], target: int) -> int:
    """Search a sorted list by halving it; count the halvings."""
    steps = 0
    low, high = 0, len(values) - 1
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if values[mid] == target:
            break
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return steps


print(f"{'n':>6} {'sum':>6} {'pairs':>10} {'halving':>8}")
for n in (500, 1_000, 2_000, 4_000):
    data = list(range(n))
    print(
        f"{n:>6} {sum_steps(data):>6} {pair_steps(data):>10,}"
        f" {halving_steps(data, n):>8}"
    )
