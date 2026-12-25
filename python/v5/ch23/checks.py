"""The stages of the nightly check. Each one takes a model and
returns findings; none of them prints, writes or decides."""

import hashlib
import json
from typing import NamedTuple

import ifcopenshell.geom
import ifcopenshell.util.element as element
import ifcopenshell.util.placement as placement
from ifctester import ids


class Finding(NamedTuple):
    rule: str
    subject: str  # a GlobalId, or two joined by "+"
    name: str
    status: str  # "pass", "fail" or "unknown"


RULES = {
    "I1": "Every door states whether it is a fire exit",
    "I2": "Every space states its net floor area",
    "R1": "Fire doors close themselves",
    "R2": "Exit doors are 1.0 m or wider",
    "R3": "Classrooms give each pupil 1.8 m2",
    "C1": "No duct runs through a beam",
}
# fmt: off
REQUIRED = {  # rule: (class, property set, property, data type)
    "I1": ("IFCDOOR", "Pset_DoorCommon", "FireExit", "IFCBOOLEAN"),
    "I2": ("IFCSPACE", "Qto_SpaceBaseQuantities", "NetFloorArea",
           "IFCAREAMEASURE"),
}
# fmt: on


def requirements(model):
    """The information requirements, as IDS checked by IfcTester."""
    doc = ids.Ids(title="Hillside nightly requirements")
    for rule, (entity, pset, name, kind) in REQUIRED.items():
        spec = ids.Specification(name=rule, ifcVersion=["IFC4"])
        spec.applicability.append(ids.Entity(name=entity))
        spec.requirements.append(
            ids.Property(propertySet=pset, baseName=name, dataType=kind)
        )
        doc.specifications.append(spec)
    doc.validate(model)
    found = []
    for spec in doc.specifications:
        failed = {e.id() for e in spec.failed_entities}
        found += [
            Finding(
                spec.name,
                e.GlobalId,
                e.Name,
                "fail" if e.id() in failed else "pass",
            )
            for e in spec.applicable_entities
        ]
    return found


def _status(value):
    if value is None:
        return "unknown"
    return "pass" if value else "fail"


def rules(model):
    """Three rules of the project, in Python. The limits are this
    fictional project's own."""
    found = []
    for door in model.by_type("IfcDoor"):
        common = element.get_pset(door, "Pset_DoorCommon") or {}
        if common.get("FireRating"):
            found.append(
                Finding(
                    "R1",
                    door.GlobalId,
                    door.Name,
                    _status(common.get("SelfClosing")),
                )
            )
        if common.get("FireExit"):
            found.append(
                Finding(
                    "R2",
                    door.GlobalId,
                    door.Name,
                    _status(door.OverallWidth >= 1.0),
                )
            )
    for space in model.by_type("IfcSpace"):
        if space.ObjectType != "Classroom":
            continue
        area = element.get_pset(
            space, "Qto_SpaceBaseQuantities", "NetFloorArea"
        )
        pupils = element.get_pset(
            space, "Pset_SpaceOccupancyRequirements", "OccupancyNumber"
        )
        enough = None
        if area is not None and pupils:
            enough = area / pupils >= 1.8
        found.append(
            Finding("R3", space.GlobalId, space.Name, _status(enough))
        )
    return found


def boxes(model, ifc_class):
    """(element, lowest corner, highest corner) of every element
    of a class that has geometry, in world coordinates."""
    settings = ifcopenshell.geom.settings()
    settings.set("use-world-coords", True)
    chosen = model.by_type(ifc_class)
    if not chosen:
        return []
    it = ifcopenshell.geom.iterator(settings, model, 1, include=chosen)
    out = []
    if it.initialize():
        while True:
            shape = it.get()
            v = shape.geometry.verts
            axes = [v[k::3] for k in range(3)]
            out.append(
                (
                    model.by_id(shape.id),
                    [min(a) for a in axes],
                    [max(a) for a in axes],
                )
            )
            if not it.next():
                break
    return out


def clashes(model, tolerance=0.001):
    """Every duct against every beam, by bounding box. For boxes
    along the axes, as here, that is exact."""
    found = []
    beams = boxes(model, "IfcBeam")
    for duct, low, high in boxes(model, "IfcDuctSegment"):
        for beam, b_low, b_high in beams:
            through = all(
                low[k] < b_high[k] - tolerance
                and b_low[k] < high[k] - tolerance
                for k in range(3)
            )
            found.append(
                Finding(
                    "C1",
                    f"{duct.GlobalId}+{beam.GlobalId}",
                    f"{duct.Name} and {beam.Name}",
                    _status(not through),
                )
            )
    return found


def fingerprint(e):
    """A short digest of what an element says about itself."""
    info = e.get_info(recursive=False)
    said = {
        k: v
        for k, v in info.items()
        if k not in ("id", "GlobalId")
        and isinstance(v, (str, int, float, bool))
    }
    said["psets"] = {
        name: {k: v for k, v in props.items() if k != "id"}
        for name, props in element.get_psets(e).items()
    }
    if getattr(e, "ObjectPlacement", None) is not None:
        matrix = placement.get_local_placement(e.ObjectPlacement)
        said["at"] = [round(float(x), 6) for x in matrix[:3, 3]]
    text = json.dumps(said, sort_keys=True, default=str)
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def changes(old, new):
    """Names of what was added, removed and changed between two
    models, matched by GlobalId."""

    def prints(model):
        return {
            e.GlobalId: (e.Name, fingerprint(e))
            for e in model.by_type("IfcProduct")
        }

    a, b = prints(old), prints(new)
    return {
        "added": sorted(b[g][0] for g in b.keys() - a.keys()),
        "removed": sorted(a[g][0] for g in a.keys() - b.keys()),
        "changed": sorted(
            b[g][0] for g in a.keys() & b.keys() if a[g][1] != b[g][1]
        ),
    }
