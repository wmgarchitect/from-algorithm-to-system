"""Taking a nested loop apart by its clues."""

from spaces import SPACES

STOREYS = ["L1", "L2", "L3"]
answer = []
for i in range(len(STOREYS)):
    total = 0
    for j in range(len(SPACES)):
        if SPACES[j]["storey"] == STOREYS[i]:
            if SPACES[j]["area"] is not None:
                total = total + SPACES[j]["area"]
    answer.append(total)
print(answer)


def spaces_on(storey):
    return [s for s in SPACES if s["storey"] == storey]


def total_area(spaces):
    return sum(s["area"] for s in spaces if s["area"] is not None)


groups = [spaces_on(storey) for storey in STOREYS]
print([len(group) for group in groups])
print([total_area(group) for group in groups])

AXES = [0.0, 4.2, 8.4, 15.9, 20.1]
pairs = list(zip(AXES, AXES[1:]))
print(pairs[:2])
print([round(b - a, 1) for a, b in pairs])
