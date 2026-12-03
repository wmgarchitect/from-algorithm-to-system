"""Panel types on a facade of 4 storeys and 8 bays."""

grid = [
    [1, 1, 2, 3, 3, 2, 1, 1],
    [1, 2, 2, 3, 3, 2, 2, 1],
    [1, 2, 4, 3, 3, 4, 2, 1],
    [5, 2, 4, 4, 4, 4, 2, 5],
]
print(len(grid), len(grid[0]), grid[2][3])

counts = [0] * 5  # one counter per type, types 1 to 5
for row in grid:
    for panel_type in row:
        counts[panel_type - 1] += 1
print(counts)

best = max(range(5), key=lambda i: counts[i])
print(f"most used: type {best + 1}, {counts[best]} of {sum(counts)}")
