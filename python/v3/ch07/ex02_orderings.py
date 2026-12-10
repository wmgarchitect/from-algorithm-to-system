"""Every ordering of two timelines that share one counter."""

from collections import Counter


def read_total(shared, mine):
    mine["seen"] = shared["untagged"]


def write_total(shared, mine):
    shared["untagged"] = mine["seen"] + mine["found"]


def interleavings(a, b):
    """Every order of the steps of a and b, each kept in order."""
    if not a:
        return [b]
    if not b:
        return [a]
    first_a = [[a[0]] + rest for rest in interleavings(a[1:], b)]
    first_b = [[b[0]] + rest for rest in interleavings(a, b[1:])]
    return first_a + first_b


def play(order):
    shared = {"untagged": 0}
    private = {"A": {"found": 2}, "B": {"found": 1}}
    for who, step in order:
        step(shared, private[who])
    return shared["untagged"]


if __name__ == "__main__":
    A = [("A", read_total), ("A", write_total)]
    B = [("B", read_total), ("B", write_total)]
    orders = interleavings(A, B)
    for order in orders:
        names = " ".join(w + s.__name__[0] for w, s in order)
        print(f"{names}  -> {play(order)}")
    print(Counter(play(order) for order in orders))
