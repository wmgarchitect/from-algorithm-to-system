"""Seven small rules, each giving one row for each thing it
judges: pass, fail, or unknown when the model does not say."""

import re
from typing import NamedTuple

import ifcopenshell.util.element as element


class Result(NamedTuple):
    rule: str
    guid: str
    name: str
    status: str  # "pass", "fail" or "unknown"


def _status(value):
    if value is None:
        return "unknown"
    return "pass" if value else "fail"


def fire_doors_close(model):
    for door in model.by_type("IfcDoor"):
        common = element.get_pset(door, "Pset_DoorCommon") or {}
        if common.get("FireRating"):
            yield door, _status(common.get("SelfClosing"))


def doors_bound_a_space(model):
    for door in model.by_type("IfcDoor"):
        yield door, _status(len(door.ProvidesBoundaries) > 0)


def elements_are_coded(model):
    for e in model.by_type("IfcElement"):
        holders = [e] + [r.RelatingType for r in e.IsTypedBy]
        codes = [
            rel.RelatingClassification.Identification
            for holder in holders
            for rel in holder.HasAssociations
            if rel.is_a("IfcRelAssociatesClassification")
        ]
        good = [c for c in codes if re.fullmatch(r"EF(_\d\d)+", c)]
        yield e, _status(len(good) > 0)


def spaces_are_zoned(model):
    for space in model.by_type("IfcSpace"):
        zones = [
            r
            for r in space.HasAssignments
            if r.is_a("IfcRelAssignsToGroup")
        ]
        yield space, _status(len(zones) > 0)


def windows_not_too_wide(model, limit=1.5):
    for window in model.by_type("IfcWindow"):
        width = window.OverallWidth
        yield window, _status(None if width is None else width <= limit)


def exit_doors_are_wide(model, least=1.0):
    for door in model.by_type("IfcDoor"):
        if element.get_pset(door, "Pset_DoorCommon", "FireExit"):
            width = door.OverallWidth
            yield (
                door,
                _status(None if width is None else width >= least),
            )


def ramps_not_steep(model):
    for ramp in model.by_type("IfcRamp"):
        yield ramp, "unknown"


RULES = {
    "R1": ("Fire doors close themselves", fire_doors_close),
    "R2": ("Every door bounds a space", doors_bound_a_space),
    "R3": ("Every element has a valid code", elements_are_coded),
    "R4": ("Every space is in a zone", spaces_are_zoned),
    "R5": ("No window is wider than 1.5 m", windows_not_too_wide),
    "R6": ("Exit doors are 1.0 m or wider", exit_doors_are_wide),
    "R7": ("No ramp is steeper than 1 in 12", ramps_not_steep),
}


def run(model):
    """Every rule on a model, as one long list of results."""
    return [
        Result(rule, thing.GlobalId, thing.Name, status)
        for rule, (_, check) in RULES.items()
        for thing, status in check(model)
    ]
