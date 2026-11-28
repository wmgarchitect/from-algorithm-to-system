"""Names assigned inside a function are local to that call."""

checked = 0


def count_global(elements):
    global checked
    for _ in elements:
        checked += 1


def count(elements):
    total = 0
    for _ in elements:
        total += 1
    return total


count_global(["W1", "W2"])
count_global(["W1", "W2"])
print(checked)
print(count(["W1", "W2"]))
print(count(["W1", "W2"]))
print("total" in globals())
