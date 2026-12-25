"""Travel distance: from the middle of a room, through the doors,
to the nearest exit. Distances are in plan and in metres."""

import heapq
import math

import ifcopenshell.util.element as element
import ifcopenshell.util.placement as placement
import ifcopenshell.util.unit as unit

from measure import bbox, mesh
from spaces import is_exit, links


def _at(model, product):
    matrix = placement.get_local_placement(product.ObjectPlacement)
    scale = unit.calculate_unit_scale(model)
    return (float(matrix[0, 3]) * scale, float(matrix[1, 3]) * scale)


def stair_length(model, stair) -> float:
    """Metres walked on a stair: its risers times the slope length
    of one step."""
    p = element.get_pset(stair, "Pset_StairCommon")
    scale = unit.calculate_unit_scale(model)
    step = math.hypot(p["RiserHeight"], p["TreadLength"]) * scale
    return p["NumberOfRiser"] * step


def connectors(model) -> dict:
    """{name: (point, cost of passing, is it an exit, spaces)}."""
    joined = links(model)
    out = {}
    for e in model.by_type("IfcDoor") + model.by_type("IfcStair"):
        if e.Name in joined:
            stair = e.is_a("IfcStair")
            cost = stair_length(model, e) if stair else 0.0
            exit_ = not stair and is_exit(e)
            out[e.Name] = (_at(model, e), cost, exit_, joined[e.Name])
    return out


def centre(space):
    low, high = bbox(mesh(space)[0])
    return ((low[0] + high[0]) / 2, (low[1] + high[1]) / 2)


def travel(model, start, closed=()):
    """(metres, [connectors passed]) from the centre of the space
    named start to the nearest exit, or (None, []) if there is no
    way out. Connectors named in closed cannot be used."""
    space = next(
        s for s in model.by_type("IfcSpace") if s.Name == start
    )
    conns = {
        k: v for k, v in connectors(model).items() if k not in closed
    }
    by_space = {}
    for name, (_, _, _, rooms) in conns.items():
        for room in rooms:
            by_space.setdefault(room, []).append(name)

    here = centre(space)
    queue = []
    for name in by_space.get(start, []):
        point, cost, _, _ = conns[name]
        heapq.heappush(
            queue, (math.dist(here, point) + cost, name, start, [name])
        )
    done = set()
    while queue:
        metres, name, room, route = heapq.heappop(queue)
        if (name, room) in done:
            continue
        done.add((name, room))
        point, _, exit_, rooms = conns[name]
        if exit_:
            return metres, route
        for beyond in rooms:
            if beyond == room:
                continue
            for other in by_space[beyond]:
                if other == name:
                    continue
                target, cost, _, _ = conns[other]
                step = math.dist(point, target) + cost
                heapq.heappush(
                    queue,
                    (metres + step, other, beyond, route + [other]),
                )
    return None, []
