"""Isolation: each timeline keeps its own result; one place combines."""

from collections import Counter
from math import comb

from ex02_orderings import interleavings


def count(shared, mine):
    mine["result"] = mine["found"]


def hand_over(shared, mine):
    shared[mine["name"]] = mine["result"]  # a slot of its own


def play(order):
    shared = {}
    private = {
        "A": {"name": "A", "found": 2},
        "B": {"name": "B", "found": 1},
    }
    for who, step in order:
        step(shared, private[who])
    return sum(shared.values())  # combined once, at the end


A = [("A", count), ("A", hand_over)]
B = [("B", count), ("B", hand_over)]
print(Counter(play(order) for order in interleavings(A, B)))
for n in [2, 3, 5, 10]:
    print(n, "steps each:", comb(2 * n, n), "orderings")
