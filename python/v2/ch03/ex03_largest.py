"""The largest deviation, without assuming anything about the data."""


def largest_wrong(values: list[int]) -> int:
    best = 0
    for v in values:
        if v > best:
            best = v
    return best


def largest(values: list[int]) -> tuple[int, int]:
    best_i = 0
    for i in range(1, len(values)):
        if values[i] > values[best_i]:
            best_i = i
    return best_i, values[best_i]


deviations = [-3, -1, -4, -2]  # mm; every panel is short
print(largest_wrong(deviations))
print(largest(deviations))
