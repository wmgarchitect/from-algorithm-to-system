"""Spaces as a graph: what bounds a space, what joins two spaces,
and which zone a space belongs to."""

from collections import deque

import ifcopenshell.util.element as element

OUTSIDE = "outside"


def links(model) -> dict:
    """{connector name: [the spaces it bounds]} for every door and
    stair that bounds at least one space."""
    out = {}
    for rel in model.by_type("IfcRelSpaceBoundary"):
        e = rel.RelatedBuildingElement
        if e is not None and (e.is_a("IfcDoor") or e.is_a("IfcStair")):
            out.setdefault(e.Name, []).append(rel.RelatingSpace.Name)
    return out


def is_exit(door) -> bool:
    return element.get_pset(door, "Pset_DoorCommon", "FireExit") is True


def graph(model) -> dict:
    """{space: {neighbour: [connectors]}}. A fire exit joins its
    space to OUTSIDE."""
    exits = {d.Name for d in model.by_type("IfcDoor") if is_exit(d)}
    g = {s.Name: {} for s in model.by_type("IfcSpace")}
    g[OUTSIDE] = {}
    for name, rooms in sorted(links(model).items()):
        ends = list(rooms)
        if len(ends) == 1 and name in exits:
            ends.append(OUTSIDE)
        if len(ends) == 2:
            a, b = ends
            g[a].setdefault(b, []).append(name)
            g[b].setdefault(a, []).append(name)
    return g


def steps_from(g, start) -> dict:
    """Breadth first: the fewest connectors between start and every
    node that can be reached from it."""
    seen = {start: 0}
    queue = deque([start])
    while queue:
        here = queue.popleft()
        for there in sorted(g[here]):
            if there not in seen:
                seen[there] = seen[here] + 1
                queue.append(there)
    return seen


def zones_of(space) -> list[str]:
    return sorted(
        rel.RelatingGroup.Name
        for rel in space.HasAssignments
        if rel.is_a("IfcRelAssignsToGroup")
        and rel.RelatingGroup.is_a("IfcZone")
    )
