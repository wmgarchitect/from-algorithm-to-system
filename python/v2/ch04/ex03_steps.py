"""Worst-case steps of a scan and of binary search."""


def scan_steps(values: list[int], target: int) -> int:
    steps = 0
    for v in values:
        steps += 1
        if v >= target:  # sorted: stop at the first larger value
            break
    return steps


def binary_steps(values: list[int], target: int) -> int:
    steps, low, high = 0, 0, len(values) - 1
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


if __name__ == "__main__":
    print(f"{'n':>9} {'scan':>9} {'binary':>7}")
    for n in (1_000, 2_000, 4_000, 1_000_000):
        values = list(range(n))
        print(
            f"{n:>9,} {scan_steps(values, n):>9,}"
            f" {binary_steps(values, n):>7}"
        )
