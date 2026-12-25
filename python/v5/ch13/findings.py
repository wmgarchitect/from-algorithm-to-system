"""Three checks on the clinic, each finding with a key that says
what it is about and nothing about when it was found."""

from dataclasses import dataclass

import ifcopenshell.util.element as element


@dataclass(frozen=True)
class Finding:
    key: str  # rule and the GlobalIds concerned
    title: str
    owner: str
    elements: tuple


def check(model) -> list[Finding]:
    out = []
    for door in model.by_type("IfcDoor"):
        p = element.get_psets(door).get("Pset_DoorCommon", {})
        if p.get("FireRating") and p.get("SelfClosing") is False:
            out.append(
                Finding(
                    f"F1/{door.GlobalId}",
                    f"Fire door {door.Name} does not close itself",
                    "architect@example.org",
                    (door.GlobalId,),
                )
            )
    proxies = model.by_type("IfcBuildingElementProxy")
    if proxies:
        ids = tuple(sorted(p.GlobalId for p in proxies))
        out.append(
            Finding(
                "M1/proxies",
                f"{len(proxies)} elements are proxies",
                "bim@example.org",
                ids,
            )
        )
    for e in model.by_type("IfcWindow"):
        coded = any(
            r.is_a("IfcRelAssociatesClassification")
            for r in e.HasAssociations
        )
        if not coded:
            out.append(
                Finding(
                    f"C1/{e.GlobalId}",
                    f"Window {e.Name} has no classification",
                    "bim@example.org",
                    (e.GlobalId,),
                )
            )
    return out
