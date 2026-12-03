"""By hand: predict every line this script prints, then run it."""


def pattern(n: int) -> str:
    if n == 0:
        return ""
    return pattern(n - 1) + str(n) + pattern(n - 1)


def deepest(group: list, depth: int = 1) -> int:
    best = depth
    for item in group:
        if isinstance(item, list):
            best = max(best, deepest(item, depth + 1))
    return best


def countdown(n: int) -> None:
    if n > 0:
        countdown(n - 1)
        print(n, end=" ")


print(pattern(3))
print(deepest(["a", ["b", ["c"]], [["d"]]]), deepest([]))
countdown(4)
print()
