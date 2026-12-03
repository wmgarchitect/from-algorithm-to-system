"""What changed between two versions of a room schedule."""

from ex04_lcs import lcs_grid_of

old = [
    ("Entry", 6.0),
    ("Living", 30.0),
    ("Kitchen", 12.0),
    ("Bath", 5.0),
    ("Bed 1", 14.0),
    ("Store", 2.5),
]
new = [
    ("Entry", 6.0),
    ("Living", 28.5),
    ("Dining", 10.0),
    ("Kitchen", 12.0),
    ("Bed 1", 14.0),
    ("Bed 2", 11.0),
    ("Bath", 5.5),
]

a, b = [n for n, _ in old], [n for n, _ in new]
g = lcs_grid_of(a, b)
lines, i, j = [], len(a), len(b)
while i or j:  # walk back through the grid from the bottom right
    if i and j and a[i - 1] == b[j - 1]:
        (name, was), (_, now) = old[i - 1], new[j - 1]
        mark = " " if was == now else "~"
        lines.append(f"{mark} {name:8} {was:5.1f} -> {now:5.1f}")
        i, j = i - 1, j - 1
    elif j and (not i or g[i][j - 1] >= g[i - 1][j]):
        lines.append(f"+ {b[j - 1]:8}          {new[j - 1][1]:5.1f}")
        j -= 1
    else:
        lines.append(f"- {a[i - 1]:8} {old[i - 1][1]:5.1f}")
        i -= 1
print("\n".join(reversed(lines)))
