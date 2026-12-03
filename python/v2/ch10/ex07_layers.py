"""Counting, set operations and duplicates on a drawing's entities."""

from collections import Counter

entities = [
    ("A-WALL", "e1"),
    ("A-DOOR", "e2"),
    ("0", "e3"),
    ("A-WALL", "e4"),
    ("walls2", "e5"),
    ("A-WALL", "e2"),
    ("Layer1", "e6"),
    ("0", "e7"),
]
standard = {"A-WALL", "A-DOOR", "A-GLAZ"}

per_layer = Counter(layer for layer, _ in entities)
print(per_layer.most_common(2))

used = set(per_layer)
print("not in standard:", sorted(used - standard))
print("standard, unused:", sorted(standard - used))

seen: set[str] = set()
repeated = []
for _, handle in entities:
    if handle in seen:  # O(1) on average
        repeated.append(handle)
    seen.add(handle)
print("repeated handles:", repeated)
