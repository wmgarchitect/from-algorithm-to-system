"""Breadth first on a plan raster: steps from the exit to every cell."""

from collections import deque

PLAN = [
    "##########",
    "#..#.....#",
    "#..#.###.#",
    "####.#...#",
    "#....#.#.#",
    "#.##...#.E",
    "##########",
]
rows, cols = len(PLAN), len(PLAN[0])
exit_cell = (5, 9)

dist = {exit_cell: 0}
queue = deque([exit_cell])
while queue:
    r, c = queue.popleft()
    for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
        inside = 0 <= nr < rows and 0 <= nc < cols
        if inside and PLAN[nr][nc] != "#" and (nr, nc) not in dist:
            dist[(nr, nc)] = dist[(r, c)] + 1
            queue.append((nr, nc))

for r in range(rows):
    line = ""
    for c in range(cols):
        if PLAN[r][c] == "#":
            line += " ##"
        elif (r, c) in dist:
            line += f"{dist[(r, c)]:3}"
        else:
            line += "  ?"  # free, but no way out
    print(line)
print("farthest cell:", max(dist.values()), "steps")
