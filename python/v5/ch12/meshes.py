"""Every element with geometry as a mesh in world coordinates,
with its bounding box, class and system."""

import multiprocessing
from dataclasses import dataclass

import ifcopenshell.geom


@dataclass
class Mesh:
    name: str
    kind: str
    system: str | None
    points: list
    triangles: list
    low: tuple
    high: tuple


def _system(element):
    for rel in element.HasAssignments:
        if rel.is_a("IfcRelAssignsToGroup"):
            return rel.RelatingGroup.Name
    return None


def load(model) -> dict[str, Mesh]:
    settings = ifcopenshell.geom.settings()
    settings.set("use-world-coords", True)
    it = ifcopenshell.geom.iterator(
        settings, model, multiprocessing.cpu_count()
    )
    out = {}
    if not it.initialize():
        return out
    while True:
        shape = it.get()
        element = model.by_id(shape.id)
        v, f = shape.geometry.verts, shape.geometry.faces
        points = [tuple(v[i : i + 3]) for i in range(0, len(v), 3)]
        out[element.Name] = Mesh(
            element.Name,
            element.is_a(),
            _system(element),
            points,
            [tuple(f[i : i + 3]) for i in range(0, len(f), 3)],
            tuple(min(p[k] for p in points) for k in range(3)),
            tuple(max(p[k] for p in points) for k in range(3)),
        )
        if not it.next():
            break
    return dict(sorted(out.items()))
