"""Where is each door, by the model's own account?"""

from relations import container, host, path


def storey_of(e):
    """The storey on e's path, or None."""
    for node in path(e):
        if node.is_a("IfcBuildingStorey"):
            return node
    return None


def door_rows(model) -> list[tuple]:
    """(door, its storey, host wall, the wall's storey), by door."""
    rows = []
    for door in model.by_type("IfcDoor"):
        wall = host(door)
        rows.append(
            (
                door.Name,
                getattr(container(door), "Name", None),
                getattr(wall, "Name", None),
                getattr(storey_of(wall), "Name", None)
                if wall
                else None,
            )
        )
    return sorted(rows)
