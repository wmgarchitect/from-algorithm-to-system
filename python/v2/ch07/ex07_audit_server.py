"""Deadline night: models reach an audit server faster than it works."""

from collections import deque

arrivals = {
    0: ["tower.ifc", "podium.ifc", "parking.ifc"],
    1: ["villa-a.ifc", "villa-b.ifc", "site.ifc", "facade.ifc"],
    3: ["tower-v2.ifc"],
}
LAST_ARRIVAL = max(arrivals)
IN_ORDER = [n for m in sorted(arrivals) for n in arrivals[m]]


def simulate(rate: int, verbose: bool) -> None:
    waiting: deque[tuple[str, int]] = deque()
    order, waits = [], []
    minute = 0
    while minute <= LAST_ARRIVAL or waiting:
        for name in arrivals.get(minute, []):
            waiting.append((name, minute))
        for _ in range(min(rate, len(waiting))):
            name, came = waiting.popleft()
            order.append(name)
            waits.append(minute - came)
        if verbose:
            print(f"minute {minute}: {len(waiting)} waiting")
        minute += 1
    print(
        f"rate {rate}/min: done in minute {minute - 1}, "
        f"longest wait {max(waits)} min, "
        f"order kept: {order == IN_ORDER}"
    )


simulate(2, verbose=True)
simulate(1, verbose=False)
