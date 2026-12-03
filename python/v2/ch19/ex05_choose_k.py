"""Panel types from a schedule without them: choosing k honestly."""

import random

from knn import classify, min_max, scale

random.seed(21)
KINDS = {  # typical (kg per m2, transmittance, thickness mm)
    "glazed": (30, 0.70, 28),
    "spandrel": (35, 0.0, 30),
    "louvre": (18, 0.45, 120),
    "solid": (45, 0.0, 60),
}
panels = []
for kind, (kg, tr, mm) in KINDS.items():
    for _ in range(12):  # schedules are noisy: vary every value
        panels.append(
            (
                (
                    random.gauss(kg, 5),
                    max(0.0, random.gauss(tr, 0.08)),
                    random.gauss(mm, 12),
                ),
                kind,
            )
        )


def loo_accuracy(k: int) -> float:
    hits = 0
    for i, (features, kind) in enumerate(panels):
        rest = (
            panels[:i] + panels[i + 1 :]
        )  # the panel itself is hidden
        ranges = min_max([f for f, _ in rest])
        data = [scale(f, ranges) for f, _ in rest]
        guess = classify(
            data, [k_ for _, k_ in rest], scale(features, ranges), k
        )
        hits += guess == kind
    return hits / len(panels)


scores = {k: loo_accuracy(k) for k in (1, 3, 5, 9, 15)}
for k, acc in scores.items():
    print(f"k={k:2}: {acc:6.1%} of {len(panels)} panels right")
print("choose k =", max(scores, key=lambda k: (scores[k], -k)))
