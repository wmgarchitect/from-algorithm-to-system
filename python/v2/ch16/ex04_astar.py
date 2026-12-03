"""A*: Dijkstra with a hint of where the goal is, on a plan raster."""

import heapq

PLAN = [
    "....................",
    "....................",
    "........#...........",
    "........#...........",
    "........#...........",
    "........#...........",
    "....................",
]
ROWS, COLS = len(PLAN), len(PLAN[0])
START, GOAL = (3, 2), (3, 17)


def search(use_hint: bool) -> tuple[int, int]:
    def hint(cell: tuple[int, int]) -> int:  # never more than the truth
        return abs(cell[0] - GOAL[0]) + abs(cell[1] - GOAL[1])

    dist = {START: 0}
    heap = [(hint(START) if use_hint else 0, START)]
    settled: set[tuple[int, int]] = set()
    while heap:
        _, cell = heapq.heappop(heap)
        if cell in settled:
            continue
        settled.add(cell)
        if cell == GOAL:
            return dist[cell], len(settled)
        r, c = cell
        for nxt in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            nr, nc = nxt
            if (
                0 <= nr < ROWS
                and 0 <= nc < COLS
                and PLAN[nr][nc] != "#"
            ):
                if dist[cell] + 1 < dist.get(nxt, 10**9):
                    dist[nxt] = dist[cell] + 1
                    key = dist[nxt] + (hint(nxt) if use_hint else 0)
                    heapq.heappush(heap, (key, nxt))
    raise ValueError("no route")


if __name__ == "__main__":
    for name, flag in [("Dijkstra", False), ("A*", True)]:
        steps, settled = search(flag)
        print(
            f"{name:9} route {steps} steps, cells settled {settled:3}"
        )
