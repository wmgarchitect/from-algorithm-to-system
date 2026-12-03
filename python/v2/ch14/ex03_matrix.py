"""The same flat as an adjacency matrix."""

from ex01_flat import DOORS

rooms = sorted({r for door in DOORS for r in door})
index = {room: i for i, room in enumerate(rooms)}
n = len(rooms)
matrix = [[0] * n for _ in range(n)]
for a, b in DOORS:
    matrix[index[a]][index[b]] = 1
    matrix[index[b]][index[a]] = 1  # symmetric: undirected

print(" " * 11 + " ".join(str(i) for i in range(n)))
for i, (room, row) in enumerate(zip(rooms, matrix, strict=True)):
    print(f"{i} {room:8} " + " ".join(str(v) for v in row))

print("Kitchen-Living door:", matrix[index["Kitchen"]][index["Living"]])
cells, used = n * n, sum(map(sum, matrix))
density = len(DOORS) / (n * (n - 1) / 2)
print(f"{used} of {cells} cells used; density {density:.2f}")
