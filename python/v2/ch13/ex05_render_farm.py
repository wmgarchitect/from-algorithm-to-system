"""A render farm: each job goes to the machine that is free first."""

import heapq

jobs = [
    ("Lobby", 40),
    ("Facade N", 25),
    ("Atrium", 60),
    ("Roof", 15),
    ("Facade S", 25),
    ("Stair", 10),
    ("Section", 30),
]


def schedule(jobs: list[tuple[str, int]], show: bool) -> int:
    machines = [(0, "M1"), (0, "M2"), (0, "M3")]  # (free at, name)
    heapq.heapify(machines)
    for view, minutes in jobs:
        free_at, name = heapq.heappop(machines)  # the earliest free
        if show:
            print(
                f"{view:9} {name}: {free_at:3} to {free_at + minutes:3}"
            )
        heapq.heappush(machines, (free_at + minutes, name))
    return max(t for t, _ in machines)


print("in arrival order, done at", schedule(jobs, show=True))
longest_first = sorted(jobs, key=lambda j: j[1], reverse=True)
print("longest first, done at", schedule(longest_first, show=False))
print(f"lower bound {sum(m for _, m in jobs) / 3:.1f}")
