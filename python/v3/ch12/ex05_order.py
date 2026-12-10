"""Rules that need other rules first: a dependency order."""

from graphlib import CycleError, TopologicalSorter

AFTER = {
    "ZONE-01": [],  # works out each wall's fire zone
    "FIRE-01": ["ZONE-01"],  # needs the zone
    "FIRE-02": ["ZONE-01", "FIRE-01"],
    "WALL-02": [],
}


def run_order(after):
    sorter = TopologicalSorter(after)
    sorter.prepare()
    order = []
    while sorter.is_active():
        ready = sorted(sorter.get_ready())  # ties: by id, every time
        order += ready
        sorter.done(*ready)
    return order


print(run_order(AFTER))
try:
    run_order({**AFTER, "ZONE-01": ["FIRE-02"]})
except CycleError as error:
    print("CycleError:", error.args[1])
