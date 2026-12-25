"""What an element says about itself, aspect by aspect, with no
instance number anywhere in it; and a short fingerprint of each
aspect that can be stored and compared next week."""

import hashlib
import json

import ifcopenshell.util.element as element
import ifcopenshell.util.placement as placement

SKIP = ("id", "type", "GlobalId", "OwnerHistory")


def aspects(e) -> dict:
    info = e.get_info(recursive=False)
    own = {
        k: v
        for k, v in info.items()
        if k not in SKIP and isinstance(v, (str, int, float, bool))
    }
    psets = {
        name: {k: v for k, v in props.items() if k != "id"}
        for name, props in element.get_psets(e).items()
    }
    kind = element.get_type(e)
    holder = element.get_container(e) or element.get_aggregate(e)
    where = None
    if getattr(e, "ObjectPlacement", None) is not None:
        matrix = placement.get_local_placement(e.ObjectPlacement)
        where = [round(float(v), 6) for v in matrix[:3].flatten()]
    codes = sorted(
        rel.RelatingClassification.Identification
        for rel in e.HasAssociations
        if rel.is_a("IfcRelAssociatesClassification")
    )
    return {
        "attributes": own,
        "properties": psets,
        "type": kind.Name if kind else None,
        "in": holder.Name if holder else None,
        "placement": where,
        "classification": codes,
    }


def digest(value) -> str:
    text = json.dumps(value, sort_keys=True, default=str)
    return hashlib.sha1(text.encode()).hexdigest()[:10]


def snapshot(model) -> dict:
    """{GlobalId: {"class", "name", and a digest for each aspect}}
    for every element and space: small enough to keep as a file."""
    out = {}
    for e in model.by_type("IfcElement") + model.by_type("IfcSpace"):
        row = {"class": e.is_a(), "name": e.Name}
        row.update({k: digest(v) for k, v in aspects(e).items()})
        out[e.GlobalId] = row
    return out
