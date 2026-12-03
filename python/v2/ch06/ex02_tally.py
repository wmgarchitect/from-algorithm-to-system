"""Two bags, one tally: what may and may not depend on order."""

from collections import Counter

from bag import Bag, ListBag

panels = [
    ("A", 2.4),
    ("B", 1.8),
    ("A", 2.4),
    ("C", 0.9),
    ("B", 1.8),
    ("A", 2.4),
]

first, second = Bag(), ListBag()
for panel in panels:
    first.insert(panel)
    second.insert(panel)

print([kind for kind, _ in first])
print([kind for kind, _ in second])

count_1 = Counter(kind for kind, _ in first)
count_2 = Counter(kind for kind, _ in second)
print(count_1, count_1 == count_2)
print(
    round(sum(area for _, area in first), 2),
    round(sum(area for _, area in second), 2),
)
print(list(first) == list(second), sorted(first) == sorted(second))
