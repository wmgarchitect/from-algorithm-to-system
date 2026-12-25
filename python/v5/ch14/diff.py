"""Compare two snapshots by GlobalId."""

ASPECTS = (
    "attributes",
    "properties",
    "type",
    "in",
    "placement",
    "classification",
)


def compare(old, new) -> dict:
    """{"added": [ids], "removed": [ids], "changed": {id: [aspects]},
    "same": count}."""
    changed = {}
    for guid in old.keys() & new.keys():
        which = [a for a in ASPECTS if old[guid][a] != new[guid][a]]
        if which:
            changed[guid] = which
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": changed,
        "same": len(old.keys() & new.keys()) - len(changed),
    }


def redrawn(old, new, result) -> list[tuple]:
    """(removed id, added id) pairs with the same class and name:
    probably one element that lost its identity."""
    pairs = []
    for gone in result["removed"]:
        for came in result["added"]:
            same = all(
                old[gone][k] == new[came][k] for k in ("class", "name")
            )
            if same:
                pairs.append((gone, came))
    return pairs
