"""A space with no type: ask its nearest neighbours."""

from knn import classify, distance, nearest
from rooms import ROOMS

data = [features for features, _ in ROOMS]
labels = [label for _, label in ROOMS]
mystery = (11.0, 1, 1, 2)  # area, windows, fixtures, doors

for i in nearest(data, mystery, 3):
    d = distance(data[i], mystery)
    print(f"{labels[i]:8} {data[i]}  distance {d:.2f}")
for k in (1, 3, 5):
    print(f"k={k}: {classify(data, labels, mystery, k)}")
