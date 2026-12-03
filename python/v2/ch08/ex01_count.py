"""Counting elements in nested groups: a loop, then recursion."""

model = [
    "Wall-01",
    "Wall-02",
    ["Door-01", "Door-02", ["Handle-01", "Hinge-01", "Hinge-02"]],
    ["Window-01", ["Glass-01", "Frame-01"]],
    "Slab-01",
]


def count_loop(group: list) -> int:
    pending = [group]  # a stack of groups not yet opened
    total = 0
    while pending:
        for item in pending.pop():
            if isinstance(item, list):
                pending.append(item)
            else:
                total += 1
    return total


def count_rec(group: list) -> int:
    total = 0
    for item in group:
        if isinstance(item, list):
            total += count_rec(item)  # the same problem, smaller
        else:
            total += 1
    return total


if __name__ == "__main__":
    print(count_loop(model), count_rec(model))
