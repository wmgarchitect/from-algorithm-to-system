"""Rules as functions, results as data. Every rule looks at the
model and yields one Result for each thing it judged, with one of
four outcomes. The limits are this project's, from its fire
strategy and its access statement; they are parameters."""

import re
from dataclasses import dataclass

import ifcopenshell.util.element as element
import ifcopenshell.util.unit as unit

from routes import travel
from spaces import graph, links, steps_from, zones_of

PASS, FAIL, NA, UNKNOWN = "pass", "fail", "n/a", "unknown"


@dataclass(frozen=True)
class Result:
    rule: str
    subject: str
    outcome: str
    note: str = ""


def minutes(rating) -> int | None:
    """The fire resistance in a label such as 'EI 30' or 'REI 60',
    in minutes; None when the label holds no number."""
    found = re.findall(r"\d+", rating or "")
    return int(found[-1]) if found else None


def clear_width(model, door, frame=0.1) -> float | None:
    """Metres a person can pass: the overall width less the frame."""
    if door.OverallWidth is None:
        return None
    return door.OverallWidth * unit.calculate_unit_scale(model) - frame


def fire_doors_close(model):
    """F1, class 1. A door with a fire rating closes itself."""
    for door in model.by_type("IfcDoor"):
        p = element.get_psets(door).get("Pset_DoorCommon", {})
        if p.get("FireRating") is None:
            yield Result("F1", door.Name, NA)
        elif p.get("SelfClosing") is None:
            yield Result(
                "F1", door.Name, UNKNOWN, "SelfClosing not stated"
            )
        elif p["SelfClosing"] is True:
            yield Result("F1", door.Name, PASS)
        else:
            yield Result("F1", door.Name, FAIL, "does not close itself")


def patient_doors_wide(model, least=0.85):
    """A1, class 2. Every door of a public or clinical room has a
    clear width of at least `least` metres."""
    rooms = {s.Name: s for s in model.by_type("IfcSpace")}
    joined = links(model)
    for door in model.by_type("IfcDoor"):
        zones = {
            z
            for r in joined.get(door.Name, [])
            for z in zones_of(rooms[r])
        }
        if not zones & {"Public", "Clinical"}:
            yield Result("A1", door.Name, NA)
            continue
        width = clear_width(model, door)
        if width is None:
            yield Result("A1", door.Name, UNKNOWN, "no overall width")
        elif width + 1e-9 >= least:
            yield Result("A1", door.Name, PASS)
        else:
            yield Result(
                "A1", door.Name, FAIL, f"clear width {width:.2f} m"
            )


def step_free(model, least=0.85):
    """A2, class 3. Every public or clinical room can be reached
    from outside without a stair and through doors of at least
    `least` metres clear width."""
    doors = {d.Name: d for d in model.by_type("IfcDoor")}
    usable = set()
    for name, door in doors.items():
        width = clear_width(model, door)
        if width is not None and width + 1e-9 >= least:
            usable.add(name)
    ground = min(
        s.Elevation for s in model.by_type("IfcBuildingStorey")
    )
    for name in list(usable):
        if element.get_container(doors[name]).Elevation != ground:
            if len(links(model).get(name, [])) == 1:
                usable.discard(name)  # an exit that is not at ground
    easy = {
        room: {
            there: by
            for there, by in nexts.items()
            if any(c in usable for c in by)
        }
        for room, nexts in graph(model).items()
    }
    reached = steps_from(easy, "outside")
    for space in model.by_type("IfcSpace"):
        if not set(zones_of(space)) & {"Public", "Clinical"}:
            yield Result("A2", space.Name, NA)
        elif space.Name in reached:
            yield Result("A2", space.Name, PASS)
        else:
            yield Result("A2", space.Name, FAIL, "no step-free route")


def travel_within(model, limit=18.0):
    """F2, class 3. From every room the nearest exit is within
    `limit` metres of walking."""
    for space in model.by_type("IfcSpace"):
        if space.Representation is None:
            yield Result("F2", space.Name, UNKNOWN, "no geometry")
            continue
        metres, _ = travel(model, space.Name)
        if metres is None:
            yield Result("F2", space.Name, FAIL, "no way out")
        elif metres <= limit:
            yield Result("F2", space.Name, PASS)
        else:
            yield Result("F2", space.Name, FAIL, f"{metres:.1f} m")


def stairs_enclosed(model, least=60):
    """F3, class 2. The walls that bound a stair space resist fire
    for at least `least` minutes."""
    for space in model.by_type("IfcSpace"):
        if "Escape" not in zones_of(space):
            yield Result("F3", space.Name, NA)
            continue
        walls = [
            b.RelatedBuildingElement
            for b in space.BoundedBy
            if b.RelatedBuildingElement.is_a("IfcWall")
        ]
        if not walls:
            note = "no wall bounds this space in the model"
            yield Result("F3", space.Name, UNKNOWN, note)
            continue
        ratings = [
            minutes(
                element.get_pset(w, "Pset_WallCommon", "FireRating")
            )
            for w in walls
        ]
        if None in ratings:
            yield Result(
                "F3", space.Name, UNKNOWN, "a wall has no rating"
            )
        elif min(ratings) >= least:
            yield Result("F3", space.Name, PASS)
        else:
            yield Result(
                "F3", space.Name, FAIL, f"{min(ratings)} minutes"
            )


RULES = [
    fire_doors_close,
    patient_doors_wide,
    step_free,
    travel_within,
    stairs_enclosed,
]


def run(model, rules=RULES) -> list[Result]:
    return [result for rule in rules for result in rule(model)]


def tally(results) -> dict:
    """{rule: {outcome: count}} with every outcome present."""
    out = {}
    for r in results:
        row = out.setdefault(
            r.rule, dict.fromkeys((PASS, FAIL, NA, UNKNOWN), 0)
        )
        row[r.outcome] += 1
    return out
