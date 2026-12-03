"""Checking a flat's plan against the adjacency rules of the brief."""

from ex01_flat import flat

REQUIRED = [("Kitchen", "Living"), ("Entry", "Hall"), ("Bed 2", "Hall")]
FORBIDDEN = [
    ("Kitchen", "Bed 1"),
    ("Kitchen", "Bed 2"),
    ("Bath", "Kitchen"),
    ("Entry", "Bath"),
]
MAX_DOORS = {"Bath": 1, "Bed 1": 1, "Bed 2": 1}  # privacy

for a, b in REQUIRED:
    if not flat.has_edge(a, b):
        print(f"MISSING   {a} - {b}")
for a, b in FORBIDDEN:
    if flat.has_edge(a, b):
        print(f"FORBIDDEN {a} - {b}")
for room, limit in MAX_DOORS.items():
    if flat.degree(room) > limit:
        print(
            f"TOO OPEN  {room}: {flat.degree(room)} doors, "
            f"limit {limit}: {sorted(flat.neighbours(room))}"
        )
checked = len(REQUIRED) + len(FORBIDDEN) + len(MAX_DOORS)
print("rules checked:", checked)
