"""An area schedule rolled up a building hierarchy."""

from typing import Any


def node(
    kind: str, name: str, *children: Any, area: float = 0.0
) -> dict:
    return {
        "kind": kind,
        "name": name,
        "area": area,
        "children": list(children),
    }


# fmt: off
building = node(
    "Building", "Block A",
    node("Storey", "L01",
         node("Space", "Flat 1A", node("Door", "D-101"), area=62.5),
         node("Space", "Flat 1B", area=48.0),
         node("Space", "Stair 1", area=14.2)),
    node("Storey", "L02",
         node("Space", "Flat 2A", area=62.5),
         node("Space", "Flat 2B", area=48.0),
         node("Space", "Stair 1", area=14.2)),
    node("Storey", "Roof",
         node("Space", "Plant room", area=15.5)),
)
# fmt: on


def schedule(item: dict, depth: int = 0) -> tuple[float, list[str]]:
    """Return the total area under item and its indented lines."""
    total = item["area"]
    below: list[str] = []
    for child in item["children"]:
        child_total, child_lines = schedule(child, depth + 1)
        total += child_total
        below += child_lines
    if total == 0:  # a door or wall: nothing to schedule
        return 0.0, []
    label = "  " * depth + f"{item['kind']} {item['name']}"
    return total, [f"{label:<26}{total:8.1f} m2", *below]


total, lines = schedule(building)
print("\n".join(lines))
